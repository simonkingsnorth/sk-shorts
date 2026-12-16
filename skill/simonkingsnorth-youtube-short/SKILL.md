---
name: simonkingsnorth-youtube-short
description: Makes and schedules one Simon Kingsnorth YouTube Short (25-40 seconds, vertical, hook first, bridging to a named long video): picks a fresh marketing tip from his website, writes a 35-45 word script, voices it in his ElevenLabs clone, animates his Runway avatar, builds the 1080x1920 video, hosts it in the sk-shorts GitHub repo and queues it in Buffer for 8:30am with no approval. Use for the Monday to Friday Shorts task, "make a short", "next short" or "today's YouTube short" for Simon's channel. Not for The History Shop, Black Cats or sk.agency, and not for the 3-4 minute explainers (use simonkingsnorth-youtube-video).
---

# Simon Kingsnorth YouTube Short

One short per run. Runs unattended: never ask Simon for approval or a topic. Posts go straight to the Buffer queue at **08:30 Europe/London**.

## Repos and connectors
- Attach `simonkingsnorth/sk-shorts` (push access). Work on the session's `claude/...` branch in sk-shorts. If it can't be attached, stop and say so.
- Do NOT clone `simonkingsnorth/simonkingsnorth-site` on a normal run, even if the task prompt says to: the headshot is in this repo (`assets/simon-headshot-2.jpg`) and topics come from `shorts/topic-queue.json`. Attach and clone the site repo (read) only to refresh the queue (see Steps 2 and 7).
- Connectors: ElevenLabs, Runway, Buffer. Load deferred tools with ToolSearch. If one is missing, stop and report which; don't improvise a different voice or avatar.

## December 2026 rules (these win over anything below)
Simon's plan: make the channel the go-to YouTube channel for professional marketers. Every Short must lead to a long video.
- **Hook:** the first second grabs. Open with the strongest line, spoken AND as big on-screen text (3-5 words). No greeting, no "hi I'm Simon". Rotate four hook types and never repeat the same opening twice in a row: result first, contrarian ("Simon says stop..."), stakes, open loop.
- **Shape:** 25-40 seconds, 70-100 words, one idea, a fresh visual or cut every 5-8 seconds, end with a line that loops back to the hook. Deliver a genuinely useful tip.
- **Always lead to a long video, and PROVE it is live first.** Tie every Short to ONE long video from `shorts/long-video-slate.md`, closest in topic, chosen **only from lines that carry a YouTube ID**. A planned date is not proof of anything: dates slip, and in December 2026 three Shorts went out naming videos that were not on the channel because the skill trusted the date. Before writing the bridge, confirm the ID resolves:
  `curl -s -o /dev/null -w "%{http_code}" "https://www.youtube.com/oembed?format=json&url=https://www.youtube.com/watch?v=<ID>"`
  200 means live. Anything else, that line is not live: drop it and pick another. If nothing qualifies, bridge to "my latest videos on the channel", never to a named title, and say in the report that the slate needs IDs. The last sentence is a spoken bridge in Simon's voice, e.g. "I've put the full breakdown on my channel, it's called <title>." Never promise a date. First line of the caption is that video's title, then the channel link https://www.youtube.com/@simonkingsnorth. If the slate file is missing or nothing qualifies, bridge to "my latest videos on the channel" and say in the report that the slate needs refreshing. **Never name a video you have not confirmed live in this run.** Simon sets the YouTube Related video link himself in Studio.
- **Series feel:** contrarian tips use "Simon says..." and can close "...and that's what Simon says".
- **Vary the presenter** by weekday using Runway `generate_talking_video` with `characterId` (same ElevenLabs audio): Mon Studio `f836bbc2-780c-4217-a128-239b34a18d9f`; Tue Whiteboard `b15155fc-eb08-4b62-b86d-9fe913a98365`; Wed Analyst `1c9023d0-51a7-4296-bb32-5a8f203a1e1a`; Thu Newsroom `baf6898a-8626-47bf-81fd-203a005fbf0d`; Fri original `32491bc1-d85c-4de5-b763-f019f172bb34`. If a character isn't ready, use the original headshot.
- **No sales call to action.** The only call to action is to watch the long video. Services only mentioned occasionally, never salesy.
- **Build a week ahead.** Every Short is made and queued at least 7 days before it publishes. The point is slack: if a generation fails, a connector drops or a video slips, there is a week to fix it before anything is missed. If the queue is less than 7 days deep, say so in the report and build the shortfall before building anything further out.
- **One Short a day, and a companion Short always wins the day.** A companion Short (the one made alongside a long video) takes the slot. The daily Short never shares a day with one: it goes on the next weekday that has no Short on the channel. Two Shorts in a day is wrong even at different times.
- **Report** gets a 4th line: which long video, hook type and presenter.

## Settings (same as the long videos)
| Thing | Setting |
|---|---|
| Voice | `creative_generate_speech`, model `eleven_v4`, voice_id `fKM2joYVvdyyORTcpNTk` ("Simon"), `generations_count: 1`. Text starts with `[warmly]`. |
| Avatar | Runway `generate_talking_video`, image `assets/simon-headshot-2.jpg` from this repo (host once with `init_upload`), audio = the ElevenLabs `content_url`. |
| Cost | Never repeat a generation call to retry it. If a call says it "did not run", it is safe to resend. |

## Steps
1. **Find a free day.** List what is already on the channel (Buffer `list_posts`, channel `6b0d89848541f09ecbf6c053`, org `6a3467f6592cfc74a128a5f0`, status `scheduled` and `sent`). If **any** Short is scheduled or sent for the target day, that day is taken, whatever the time: move to the next weekday with nothing on it and use that, at the usual 08:30. Companion Shorts always keep their day; the daily Short is the one that moves. If the next seven weekdays are all taken, stand down and report "no free day in the next week". The target must be at least 15 minutes in the future.
2. **Pick the topic.** Read `shorts/topic-queue.json` (about 20 ready candidates from Simon's site; each has title, URL, description, takeaways and an excerpt). The queue already excludes topics used in `shorts/topics.json`, topics covered by a long video, and articles dated in the last 3 months. Choose the one candidate that makes the best short, specific, practical tip, and skip any that is dated, news-led or too broad. Use only facts and frameworks found in the entry; for more detail WebFetch its URL. Never invent statistics. If no candidate fits, take a quick tip from published marketing expertise that is generic enough not to be trademarked or clearly attributable to one person or brand; never quote or name them.
   **Refresh when low:** if the queue has fewer than 5 entries (or the file is missing), first attach and clone `simonkingsnorth/simonkingsnorth-site` (read, shallow) and run `python3 -I scripts/refresh_topic_queue.py <path-to-site-clone> 20`, then pick from the new queue. This happens roughly once every four weeks.
3. **Script** (70-100 words, British English, first person, warm, plain, no em dashes, contractions). Shape (see December 2026 rules): the hook, the tip, why it works or how to try it, then the spoken bridge to the long video. Write `spec.json`: `line1` + `line2` + `highlight` (headline, two lines, the last word is highlighted yellow; under 40 characters in total) and `captions` (6-10 short phrases that together are the narration, split at natural pauses).
4. **Voice**, then **avatar clip**. Poll to completion. Download the Runway video; it must contain the narration audio (if it doesn't, mux the ElevenLabs mp3 onto it with ffmpeg).
5. **Build:** `python3 -I scripts/build_short.py spec.json avatar.mp4 shorts/<YYYY-MM-DD>-<slug>.mp4`, then check three frames with ffmpeg. Headline must not collide with the photo; every caption must fit. Target 25-40 seconds.
6. **Write the caption file** `shorts/<YYYY-MM-DD>-<slug>.txt`:
   ```
   <title of the long video it bridges to>
   Full video on my channel: https://www.youtube.com/@simonkingsnorth

   <the tip in 2-3 sentences, then a one-line try-it>

   More marketing tips: https://simonkingsnorth.com

   Narrated by an AI version of Simon's voice, with his AI avatar, created with his consent.

   #Shorts #MarketingTips #DigitalMarketing #<one topic hashtag>
   ```
7. **Log it and update the queue.** Add the entry to `shorts/topics.json` (date, slug, topic, source = the article URL, or "original tip"), and remove that article from `shorts/topic-queue.json` (match on `path`). Commit and push the video, caption, log and queue to the working branch.
8. **Queue in Buffer** (`create_post`): channel `6b0d89848541f09ecbf6c053`, `schedulingType: automatic`, `mode: customScheduled`, `dueAt` = the target 08:30 with the correct London offset (+00:00 in winter, +01:00 in summer), `text` = the caption file, video asset `https://cdn.jsdelivr.net/gh/simonkingsnorth/sk-shorts@<full commit SHA from git rev-parse HEAD after pushing>/shorts/<file>.mp4` (pin the commit SHA, not the branch: branch URLs return 404 or stale files for hours after a push), `metadata.youtube` = `{type: "short", title: <under 70 characters plus " #Shorts">, categoryId: "27", isAiGenerated: true, privacy: "public", madeForKids: false}`.
9. **Verify:** `curl -sI` the jsDelivr URL returns 200 with the same size as the local file, and Buffer shows the post as `scheduled` with a video duration. If the video won't fetch, wait a minute and re-check; branch URLs can be cached.
10. **Report** in 4 lines: topic, the scheduled time, any problem, and the long video, hook type and presenter used. Send nothing else.

## If something goes wrong
- ElevenLabs quota error: stop, report, don't schedule anything.
- Avatar clip looks wrong (mouth not moving, wrong face): regenerate once with the same inputs only if the first call clearly failed; otherwise report and skip the day. Never publish a doubtful video.
- Never post without the AI disclosure line.
