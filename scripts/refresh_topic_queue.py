#!/usr/bin/env python3
"""Rebuild shorts/topic-queue.json: a shortlist of fresh Short topics from the site.

Usage: python3 -I scripts/refresh_topic_queue.py <path-to-simonkingsnorth-site> [queue-size]

Reads every article in <site>/src/content/articles, drops anything that is
  - dated within the last 3 months,
  - already used in shorts/topics.json (matched on the article path in `source`),
  - already the subject of a long video (<site>/course-production/youtube/scripts-*.json, `page`),
then picks `queue-size` (default 20) entries, at most 3 per topic tag so subjects vary,
newest first, skipping time-bound titles (news, named updates, trend roundups). Writes shorts/topic-queue.json.
Daily runs read ONLY that small file, so they do not need to clone the site repo.
"""
import glob, json, os, re, sys, datetime

site = sys.argv[1]
size = int(sys.argv[2]) if len(sys.argv) > 2 else 20
root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

def fm(text):
    m = re.match(r'---\n(.*?)\n---\n?(.*)', text, re.S)
    if not m: return None, ''
    head, body = m.groups()
    out = {}
    for line in head.split('\n'):
        k = re.match(r'^(\w+):\s*(.*)$', line)
        if k: out[k.group(1)] = k.group(2).strip()
    return out, body

def val(s):
    if s is None: return ''
    s = s.strip()
    if s.startswith('['):
        try: return json.loads(s)
        except Exception: return []
    return s.strip('"')

def clean(body, n=420):
    body = re.sub(r'\[([^\]]+)\]\([^)]+\)', r'\1', body)
    body = re.sub(r'[#>*_`|]', '', body)
    body = re.sub(r'\s+', ' ', body).strip()
    return body[:n]

used = set()
tp = os.path.join(root, 'shorts', 'topics.json')
if os.path.exists(tp):
    for e in json.load(open(tp)):
        s = e.get('source', '')
        if 'simonkingsnorth.com' in s:
            used.add('/' + s.split('simonkingsnorth.com/', 1)[1].strip('/') + '/')

long_pages = set()
for f in glob.glob(os.path.join(site, 'course-production', 'youtube', 'scripts-*.json')):
    try:
        for e in json.load(open(f)):
            if e.get('page'): long_pages.add(e['page'])
    except Exception: pass

cutoff = (datetime.date.today() - datetime.timedelta(days=92)).isoformat()
cands = []
for f in glob.glob(os.path.join(site, 'src', 'content', 'articles', '*.md')):
    head, body = fm(open(f, encoding='utf-8').read())
    if not head: continue
    path = val(head.get('path')); date = val(head.get('date'))
    if not path or not date or date > cutoff: continue
    if path in used or path in long_pages: continue
    tk = val(head.get('takeaways'))
    if not tk: continue
    topics = val(head.get('topics')) or ['other']
    cands.append({
        'path': path, 'url': 'https://simonkingsnorth.com' + path,
        'title': val(head.get('title')), 'date': date,
        'updated': val(head.get('updated')) or date,
        'topic': topics[0] if isinstance(topics, list) and topics else 'other',
        'description': val(head.get('description')),
        'takeaways': tk if isinstance(tk, list) else [],
        'excerpt': clean(body),
    })

# Time-bound pieces (news, named updates, trend roundups) make poor evergreen tips: skip them.
TIME_BOUND = re.compile(r'(\b20[12]\d\b|update|trends?\b|news|future of|what lasted|predictions?|this week|how to start a podcast)', re.I)
cands = [c for c in cands if not TIME_BOUND.search(c['title'])]
# Newest articles first (more likely to match how Simon writes and thinks now).
cands.sort(key=lambda c: c['date'], reverse=True)
per, picked = {}, []
for c in cands:
    if per.get(c['topic'], 0) >= 3: continue
    per[c['topic']] = per.get(c['topic'], 0) + 1
    picked.append(c)
    if len(picked) >= size: break

out = {'generated': datetime.date.today().isoformat(), 'eligible_total': len(cands), 'queue': picked}
json.dump(out, open(os.path.join(root, 'shorts', 'topic-queue.json'), 'w'), indent=1, ensure_ascii=False)
print(f"eligible {len(cands)}, queued {len(picked)} -> shorts/topic-queue.json")
