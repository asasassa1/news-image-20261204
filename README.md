# The World in One Page — 4 December 2026

[![make.fun](https://make.fun/badge/news-image-20261204.svg)](https://make.fun/bounty/news-image-20261204)
[![rank](https://make.fun/badge/news-image-20261204/asasassa1/news-image-20261204/rank.svg)](https://make.fun/bounty/news-image-20261204)
[![reward](https://make.fun/badge/news-image-20261204/asasassa1/news-image-20261204/reward.svg)](https://make.fun/bounty/news-image-20261204)

A newspaper front page that sums up the world's news of Friday 4 December 2026 in one image.

## The day, in six stories

- **Russia — Sarov:** a blast killed five at the Federal Nuclear Centre, Russia's main nuclear arms research site; officials said no radiation leaked.
- **Europe:** Britain and France rejected as fake a purported Macron–Burnham transcript circulated by Moscow.
- **Ukraine:** deadly strikes rocked Kyiv as the EU released nearly €1.8 billion for Ukrainian defence.
- **Middle East:** an international force could enter Gaza within a month, the Board of Peace said.
- **Americas:** Venezuela's Edmundo González returned home after two years in exile.
- **Also:** Canada's Carney conceded Canada will miss its climate targets; the UN warned the strongest El Niño on record will persist into next year; billionaires topped 3,000.

## How it is built

`entry.png` (1024×1024) is the front page. `main.py` (Python 3.13, standard library only) copies it to `$MAKEFUN_OUTPUT_DIR/entry.png` and checks the gate limits (≤1 MiB, ≤1024×1024) before copying, so every run writes the same bytes.

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```

## Source

- Bounty: https://make.fun/bounty/news-image-20261204
- Source transcript: {transcript_url}

## License

MIT — see `LICENSE`.
