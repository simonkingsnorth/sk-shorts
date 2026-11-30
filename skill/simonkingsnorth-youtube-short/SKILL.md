---
name: simonkingsnorth-youtube-short
description: Makes and schedules one Simon Kingsnorth YouTube Short (about 15 seconds, vertical): picks a fresh marketing tip from his website, writes a 35-45 word script, voices it in his ElevenLabs clone, animates his Runway avatar, builds the 1080x1920 video, hosts it in the sk-shorts GitHub repo and queues it in Buffer for 8:30am with no approval. Use for the Monday to Friday Shorts task, "make a short", "next short" or "today's YouTube short" for Simon's channel. Not for The History Shop, Black Cats or sk.agency, and not for the 3-4 minute explainers (use simonkingsnorth-youtube-video).
---

# Simon Kingsnorth YouTube Short

One short per run. Runs unattended: never ask Simon for approval or a topic. Posts go straight to the Buffer queue at **08:30 Europe/London**.

## Repos and connectors
- Attach `simonkingsnorth/sk-shorts` (push access) and `simonkingsnorth/simonkingsnorth-site` (read; headshot and content). Work on the session's `claude/...` branch in sk-shorts. If a repo can't be attached, stop and say so.
- Connectors: ElevenLabs, Runway, Buffer. Load deferred tools with ToolSearch. If one is missing, stop and report which; don't improvise a different voice or avatar.

## Settings (same as the long videos)
| Thing | Setting |
|---|---|
| Voice | `creative_generate_speech`, model `eleven_v4`, voice_id `fKM2joYVvdyyORTcpNTk` ("Simon"), `generations_count: 1`. Text starts with `[warmly]`. |
| Avatar | Runway `generate_talking_video`, image `public/img/simon-headshot-2.jpg` from the site repo (host once with `init_upload`), audio = the ElevenLabs `content_url`. |
| Cost | Never repeat a generation call to retry it. If a call says it "did not run", it is safe to resend. |

## Steps
1. **Check the day.** If a Short is already scheduled or sent on the channel for the target slot (Buffer `list_posts`, channel `6b0d89848541f09ecbf6c053`, org `6a3467f6592cfc74a128a5f0`), target the next weekday's 08:30 instead. The target must be at least 15 minutes in the future.
2. **Pick the topic.** Read `shorts/topics.json` in sk-shorts. Choose one short, specific tip from Simon's site (`src/content/articles`, book pages, guides, services) on a subject that neither a Short nor a long video (`course-production/youtube/scripts-*.json`) nor an article dated in the last 3 months has covered specifically. Use only facts and frameworks found on the site. If nothing fresh fits after a real look, take a quick tip from published marketing expertise that is generic enough not to be trademarked or clearly attributable to one person or brand; never quote or name them, and never invent statistics.
3. **Script** (35-45 words, British English, first person, warm, plain, no em dashes, contractions). Shape: the hook, the tip, one line on why it works or how to try it. Optional last line pointing to the site only if natural. Write `spec.json`: `line1` + `line2` + `highlight` (headline, two lines, the last word is highlighted yellow; under 40 characters in total) and `captions` (3-5 short phrases that together are the narration, split at natural pauses).
4. **Voice**, then **avatar clip**. Poll to completion. Download the Runway video; it must contain the narration audio (if it doesn't, mux the ElevenLabs mp3 onto it with ffmpeg).
5. **Build:** `python3 -I scripts/build_short.py spec.json avatar.mp4 shorts/<YYYY-MM-DD>-<slug>.mp4`, then check three frames with ffmpeg. Headline must not collide with the photo; every caption must fit. Target 12-20 seconds, about 2-5 MB.
6. **Write the caption file** `shorts/<YYYY-MM-DD>-<slug>.txt`:
   ```
   <the tip in 2-3 sentences, then a one-line try-it>

   Weekly marketing tips: https://simonkingsnorth.com

   Narrated by an AI version of Simon's voice, with his AI avatar, created with his consent.

   #Shorts #MarketingTips #DigitalMarketing #<one topic hashtag>
   ```
7. **Add the entry** to `shorts/topics.json` (date, slug, topic, source). Commit and push the video, caption and log to the working branch.
8. **Queue in Buffer** (`create_post`): channel `6b0d89848541f09ecbf6c053`, `schedulingType: automatic`, `mode: customScheduled`, `dueAt` = the target 08:30 with the correct London offset (+00:00 in winter, +01:00 in summer), `text` = the caption file, video asset `https://cdn.jsdelivr.net/gh/simonkingsnorth/sk-shorts@<full commit SHA from git rev-parse HEAD after pushing>/shorts/<file>.mp4` (pin the commit SHA, not the branch: branch URLs return 404 or stale files for hours after a push), `metadata.youtube` = `{type: "short", title: <under 70 characters plus " #Shorts">, categoryId: "27", isAiGenerated: true, privacy: "public", madeForKids: false}`.
9. **Verify:** `curl -sI` the jsDelivr URL returns 200 with the same size as the local file, and Buffer shows the post as `scheduled` with a video duration. If the video won't fetch, wait a minute and re-check; branch URLs can be cached.
10. **Report** in 3 lines: topic, the scheduled time, and any problem. Send nothing else.

## If something goes wrong
- ElevenLabs quota error: stop, report, don't schedule anything.
- Avatar clip looks wrong (mouth not moving, wrong face): regenerate once with the same inputs only if the first call clearly failed; otherwise report and skip the day. Never publish a doubtful video.
- Never post without the AI disclosure line.
