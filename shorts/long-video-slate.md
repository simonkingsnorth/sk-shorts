# Long-video slate.
#
# A Short may bridge ONLY to a line that has a YouTube ID. No ID means the video is
# not on the channel yet, whatever its planned date says. Planned dates slip; the ID
# is the only proof the video exists.
#
# Format: YYYY-MM-DD | <youtube id or "-"> | Title
#
# Before bridging, confirm the ID resolves:
#   curl -s -o /dev/null -w "%{http_code}" "https://www.youtube.com/oembed?format=json&url=https://www.youtube.com/watch?v=<ID>"
# 200 means live. Anything else, treat the line as not live.
#
# If no line qualifies, bridge to "my latest videos on the channel" and say so in the report.

2026-12-??  | -                 | Simon Tests Marketing: I Scored Five Brands on Trust. Here Is How to Build It
2026-12-21 | lv1q9CGHXkg       | Simon Says: You Do Not Need a PR Agency. Here Is How to Get Press Yourself (scheduled, private until 21 Dec 07:00)
2026-12-??  | -                 | Simon Tests Marketing: I Reviewed Five Brands' TikTok Accounts. What Works and What Doesn't
2026-12-23 | mlDv_4JDLqY       | This Week in Marketing: The 2026 Marketing Year in Review: What Actually Changed (scheduled, private until 23 Dec 07:00)
2026-12-??  | -                 | Simon Says: Your Email List Is Worth More Than Your Followers
2026-12-??  | -                 | Simon Tests Marketing: Can AI Run a Whole Marketing Strategy? I Tested It
2026-12-28 | S4p0mxSdY-A       | Simon Says: How to Brief an Agency Without Wasting Money (The 9-Part Brief) (scheduled, private until 28 Dec 07:00)
2026-12-30 | 1z8Z0ayausM       | Simon Says: Build Your 2027 Marketing Plan In January (8 Steps, With The Data) (scheduled, private until 30 Dec 07:00)
2026-12-??  | -                 | Simon Says: How I Would Spend a First £1,000 on TikTok Ads
2027-01-04 | jcvR9aj-5k8       | Simon Says: Email Marketing in 2027: What Still Works and What to Stop (scheduled, private until 4 Jan 07:00)
2027-01-??  | -                 | Simon Says: Content Marketing in 2027. Do Fewer Things and Do Them Better
2027-01-??  | -                 | Simon Tests Marketing: I Ran the GEO Checklist on My Own Website. Here Is the Score
2027-01-??  | -                 | This Week in Marketing: 10 Conversion Tests to Run in January

# Already live on the channel, safe to bridge to:
2026-12-17 | vYdmyRfuTgs | 10 Marketing Trends That Will Define 2027 (With The Data)
2026-12-16 | 3ZegOUM5e6Y | Stop Redesigning Your Website. Fix These 5 Conversion Killers First
2026-12-16 | KMNcpA4UBP0 | How to use TikTok for marketing: organic and paid
2026-12-15 | Mr3AcUKylHg | Web 3.0 marketing: what has arrived and what hasn't
2026-12-14 | V6i67OQIEr4 | Marketing on a budget: how to make limited resources go further
2026-12-10 | QuVjh1f_Zog | How to build a remote marketing team that works
2026-12-07 | 6joIp-VzGp4 | What happens when everyone has a personal brand
2026-12-05 | rUQQWl_GYqo | Is podcast marketing still worth it for brands
2026-12-03 | fsi_FpC0pfo | Your CRM is more powerful than ChatGPT
2026-12-01 | BNzxF_CwGIY | Why the safest brands are the easiest to ignore
2026-11-28 | kDIoILke6fA | B2B marketing strategy: an eight step framework
2026-11-26 | 17wxi8VgFb4 | The psychology of viral content

# The marketers-and-AI survey video is planned for Feb 2027 (survey closes end of January).
# When a video goes live, put its ID on its line and move it into the live block.
