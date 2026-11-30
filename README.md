# sk-shorts

Hosting for Simon Kingsnorth's YouTube Shorts. Buffer fetches each video from here via jsDelivr and publishes it to the Simon Kingsnorth YouTube channel.

## Layout
- `shorts/<YYYY-MM-DD>-<slug>.mp4`: vertical 1080x1920, H.264/AAC, faststart, about 5MB or less
- `shorts/<YYYY-MM-DD>-<slug>.txt`: the caption used as the YouTube description

## Publishing routine
1. Compress: `ffmpeg -i in.mp4 -c:v libx264 -preset slow -crf 20 -maxrate 2800k -bufsize 5600k -pix_fmt yuv420p -c:a aac -b:a 128k -movflags +faststart out.mp4`
2. Commit and push to the working branch (or main once Simon approves).
3. Video URL: `https://cdn.jsdelivr.net/gh/simonkingsnorth/sk-shorts@<commit SHA>/shorts/<file>.mp4`
4. Schedule in Buffer: YouTube channel, type `short`, category 27, AI-generated flag on, caption ending with the AI disclosure line.

Buffer posting slots on this channel: Thu 20:45, Fri 18:12, Sat 19:57 (Europe/London).
