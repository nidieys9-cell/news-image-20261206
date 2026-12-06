[![make.fun · news-image-20261206](https://make.fun/badge/news-image-20261206.svg)](https://make.fun/bounty/news-image-20261206?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261206)
[![rank](https://make.fun/badge/news-image-20261206/nidieys9-cell/news-image-20261206/rank.svg)](https://make.fun/bounty/news-image-20261206/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261206)
[![reward](https://make.fun/badge/news-image-20261206/nidieys9-cell/news-image-20261206/reward.svg)](https://make.fun/bounty/news-image-20261206?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261206)

[make.fun bounty: Sum up 6 December's world news in one image](https://make.fun/bounty/news-image-20261206)

# news-image-20261206

**The Sunday Globe** — a 1024×1024 broadsheet front page summing up
Sunday 6 December 2026 in 21 stories: three lead panels (Fort Hood
execution, Fujian tunnel fire, Gambia votes) over six region cards
(North America, Middle East, Europe, Asia-Pacific, Tech & Markets,
Also today) and a "Day in numbers" strip. Every item happened on, or
was first reported on, 6 December 2026; where the event itself fell on
an earlier day the wording says so.

## Files

- `main.py` — runtime program (stdlib only): copies `entry.png` to
  `/output/entry.png`. Running it twice writes identical bytes.
- `entry.png` — the finished image (1024×1024 PNG).
- `draw.py` — build-time renderer (Pillow), written from scratch for
  this day; not used at runtime.
- `NEWS.md` — the fact list with source notes for all 21 items.
- `NOTES.md` — build notes and iteration log.

## Run locally

```sh
python3 draw.py            # rebuild entry.png
mkdir -p out && python3 main.py out/entry.png
```

## License

MIT — see `LICENSE`.
