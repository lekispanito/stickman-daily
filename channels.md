# channels.md

Channel setup and workflow rules. Lines marked (GUESS) are Claude's draft. Correct or delete them.

## My channel

- Name: TODO
- Link: TODO
- Niche: the worst jobs in history, and what a day doing them was really like
- Viewer: (GUESS) someone who found history boring at school but likes a grim, funny story in the evening
- Angle: one job per video. "You" do the job. Real history, invented "you"

## Video format

- Long-form, 16:9, 1080p
- About 10 minutes: 1,350-1,450 spoken words, no more than 7,400 characters
- Ten sections: hook, the turn, seven body sections including the payoff, the close
- Cold open. No intro, no greeting, no subscribe pitch
- One question at the end, asking viewers for the next job
- Title under 60 characters

## Visual style

Use this wording in every image prompt:

> Stickman illustration. Round white heads, thick black outlines, detailed period clothes, painted
> backgrounds, warm light. 16:9. No text in the image.

- Make one reference image first and pass it to every scene image, so the style stays the same
- "You" wears the same outfit in every scene unless the script changes it
- Put counters, signs and labels on in the edit, not inside the generated image
- Slow zooms and pans on every still, because each one stays up for about 29 seconds

## Credit budget per video (kloudboard)

| Item | Setting | AI credits |
|---|---|---|
| Voice-over | standard quality, word timestamps on | 4.5 |
| Reference image | nano-banana-pro, 16:9 | 1.1 |
| Scene images | 20 x nano-banana-2, 16:9 | 12.0 |
| Music | 60 seconds, looped | 1.1 |
| **Total** | | **18.7** |
| Spare | about two image redos | 1.3 |
| **Hard limit** | | **20** |

Prices were checked when this file was written. Check again before every video.

## Workflow rules

1. **Topic.** Take the first line in `topics.md` starting with `- [ ]`. If there is none, suggest five and wait for a pick.
2. **Research.** Name a source for every date, wage, distance, death and quote. No source, no line.
3. **Script.** Follow `voice.md`. Use exactly 20 `[ON SCREEN: ...]` notes, at least one per section.
4. **Check.** I approve the script before any audio is made.
5. **Cost.** Quote the credits and the balance, then wait for my OK. Every video, every time.
6. **Reference image.** Make it, then check it downloads. If it does not, stop there.
7. **Assets.** Voice-over, then 20 scenes in script order, then music.
8. **Assemble.** Time scenes and captions to the word timestamps, music quietly underneath, render with ffmpeg.
9. **Hand over.** Give me the video, title, description, sources and credits spent. Mark the topic `- [x]`.
10. **Never publish.** I upload.

Topic line format: `- [ ] Gong farmer, Tudor England`

## Channels to watch

`/yt-viral` uses this list. Claude picked these from a YouTube search. Replace them with your own.

- Bernard: https://www.youtube.com/channel/UC_FStSURaDad8-xo6jH1j4Q
- stick figurist: https://www.youtube.com/channel/UC-zAkTO8TC34Z-TQUmu-RrQ
- Maximus: https://www.youtube.com/channel/UCJgTBuO9fbNvgL_IS8pqtqg
- Serious History: https://www.youtube.com/channel/UCXI2sj5kaCfMCkYcGk1m44A
- Lost Legacy: https://www.youtube.com/channel/UC96yqt8xjtShTpgdoIo0Lqg
- Chat History: https://www.youtube.com/channel/UCicVSNyM7PMXEzdoAsTB02w
- Kelevin: https://www.youtube.com/channel/UCSr1IfJpfmMu1UBZcQYgR8A
- Medieval Times Discovered: https://www.youtube.com/channel/UCyWu1tIrHSMmserB-U5NV_g
