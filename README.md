# The World in One Day — Thursday 26 November 2026

[![make.fun](https://make.fun/badge/news-image-20261126.svg)](https://make.fun/bounty/news-image-20261126)
[![rank](https://make.fun/badge/news-image-20261126/akbare12/news-26-b8-numbers/rank.svg)](https://make.fun/bounty/news-image-20261126)
[![reward](https://make.fun/badge/news-image-20261126/akbare12/news-26-b8-numbers/reward.svg)](https://make.fun/bounty/news-image-20261126)

One image summing up the world's news of **Thursday 26 November 2026**,
built for the [make.fun news-image-20261126](https://make.fun/bounty/news-image-20261126)
bounty ($100, top 50). 50 stories, 15+ regions, 1024×1024, under 1 MiB.

## The day in three stories

- **Macy's 100th Thanksgiving parade postponed by storm** — the first
  weather postponement in the parade's history; gusts to 60 mph ground the
  giant balloons. Rescheduled to Saturday 28 Nov, 08:30 ET.
- **IRGC claims 2 tankers hit by mines in the Strait of Hormuz** — Tehran
  says a supertanker carrying 2 million barrels was among them. The claim
  is unverified; UKMTO confirmed a separate blast near a tanker west of
  Dubai. Brent rose to $93.8.
- **Global markets rebound as Trump tariffs look milder** — Europe and Asia
  rise as the new levies on 14 partners will not stack on July's tariffs;
  STOXX 600 +1.6%.

## Inside the image

- **10 cards:** Gaza, Kyiv, Bogor, Netanyahu, North Korea, SpaceX
  Starmind (1m orbital data satellites), UK migration (77,000, lowest
  since 1997), Russia's record post-Soviet military budget, the Bangkok
  oil depot blast, and the Germany synagogue-plot arrests.
- **ALSO column:** 37 more stories from the same day. Every story is
  tagged `[C]` confirmed, `[R]` reported, or `[CL]` claim.
- **DATE CHECK strip:** the near-misses deliberately left out — COP31
  failed 22 Nov, Shenzhou-24 launched 25 Nov, the Cairo tanker blast
  (31 dead) 25 Nov, the Cartagena hostages freed 25 Nov, and more.
- **World map:** numbered pins for every card and hero story, with a
  legend naming each place. Pins sit on the story's real location; the
  Gaza and Jerusalem pins are nudged apart with leader lines so they
  never overlap.
- **Layout (V6):** masthead on top; staggered heroes — the big Macy's
  panel on the left, Hormuz and tariffs stacked on the right; cards in
  2 rows of 5; map bottom-left, ALSO bottom-right. No label is ever
  drawn on top of scene art: every caption sits in a solid band below
  its picture.

## How it is built

- `gen.py` renders `entry.png` at build time with Pillow (1024×1024).
  Every text line is measured with PIL font metrics and asserted to fit
  its box before the image is written.
- `main.py` is standard-library only (`os` + `shutil`): it copies the
  shipped `entry.png` to `MAKEFUN_OUTPUT_DIR/entry.png`. The grader runs
  with no network and nothing installed, so the program never imports
  Pillow or anything else.

## Verify

```sh
python3 gen.py          # rebuild entry.png (all fit-asserts must pass)
python3 -m venv /tmp/venv-stdlib
/tmp/venv-stdlib/bin/python main.py   # stdlib-only sim, no Pillow
sha256sum entry.png out/entry.png     # both runs must match byte for byte
```

The image is 1024×1024 PNG, 193,011 bytes — inside the 1 MiB cap.


## License

MIT — see [LICENSE](LICENSE).
