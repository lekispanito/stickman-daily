# Status: stopped, no video yet

**Why:** this environment's network settings block `s3.eu-central-003.backblazeb2.com`, where kloudboard stores its files. The first image was made but the download was refused. The voice-over and music come from kloudboard too, and the render needs them here. `channels.md` rule 6 says to stop if the first image doesn't download, so I did.

**To fix it:** allow `s3.eu-central-003.backblazeb2.com` in the environment's network settings. Also allow `en.wikipedia.org` and the other sites listed in `script.md` if you want sources opened and checked.

**Then:** ask for this folder to be finished. The scheduled run skips anything in `topics.md`, so on its own it will pick a new topic.

## Credits

| | |
|---|---|
| Balance at the start | 18.4 |
| Spent (channel lookup, scene 1) | 0.7 |
| Balance now | 17.7 |
| Needed to finish (19 scenes, voice, music) | about 17 |

That leaves room for about one image redo. The monthly allowance is 20, so it covers about one video a month, not one a day.

kloudboard's own AI editor could avoid the download, but it lists about 17 to 65 credits for a clip of about a minute, so it would not fit the budget.

## Done

- Topic picked, script written, title and thumbnail paired
- Scene 1 of 20 (`scenes/01.jpg`, the preview copy, 1376x768). It sets the style, as there was no earlier video to match. The shovel has a blade at both ends, so redo it if credits allow.

## Not done

- Voice-over, scenes 2-20, music, captions, render

## Notes

- **Topic:** "Why It Sucks to Be..." reaches 8x the channel's median on Bernard, and "The Most Miserable Jobs in History" got 2.3x on Chat History. View counts came from YouTube's public feeds of each channel's latest videos.
- `/yt-viral` and `/yt-package` are not installed here. I used `swipe.py` and `title.py` from the repo instead.
- There is no `retention-notes.md`, and no channel is connected in kloudboard, so nothing here is based on your retention.
- The voice is the deadpan draft in `voice.md`, which still has TODOs.
