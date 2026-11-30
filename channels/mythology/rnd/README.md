# R&D loop for the mythology reels

Set up 30 Nov 2026 from the research report `reports/Mythology reels growth research.md` (outside the repo, in the
`shorts research` folder). The report's main finding: we measure almost nothing (7 of 28 reels had any numbers, none
had "stayed to watch"), while the first seconds decide distribution. This loop fixes that. Four parts:

1. **Measure** every reel the same way. 2. **Test** one thing at a time, fairly. 3. **Log** every test.
4. **Decide** with fixed rules, and keep every rule in `PLAYBOOK.md` with its evidence and an expiry date.

## 1. Measure

| What | Where it comes from | Tool |
|---|---|---|
| What each render used (length, hook, camera grammar, upgrades on/off, QC numbers) | written by every render | `myth_out/rnd/features/<video>_<lang>.json` |
| Views, likes, comments, shares at **24 h, 72 h, 7 d** | YouTube Studio / Instagram insights | `results.py add` -> `myth_out/rnd/results.csv` |
| **Stayed to watch %** (YouTube; the opposite of swiped away) | Studio only: it is NOT in the YouTube API | screenshot -> `results.py add --stayed` |
| **3-second skip rate %** (Instagram, since Dec 2025) | Instagram insights (also in the Graph API as `reels_skip_rate`) | `results.py add --skip` |
| Which reels still need a reading | posting calendar + log | `results.py due` |

Numbers are compared against the **median of the previous 10 reels** at the same age and platform (`results.py
table`), never against the last reel (after a hit the next reel usually does worse whatever we change).
Since 31 Mar 2025 YouTube's public Shorts views count every replay: prefer engaged views and stayed-to-watch.
The data files live in `myth_out/` (private); only code and rules are in this public repo.

Waiting for the owner's approval (each needs a sign-in or a download): a daily pull from the YouTube Analytics API
(retention curve `audienceWatchRatio`, engaged views, average % viewed; bulk reports expire after 60 days) and the
Instagram Graph API (`reels_skip_rate`, views, reach, shares, saves). Until then: Studio screenshots.

## 2. Test

With one reel a day the sample is the number of reels, not viewers, so tests must be paired or long:

| Design | Use for | Note |
|---|---|---|
| **Same story, two variants** (Instagram Trial Reels, a day apart, same hour, alternate which goes first) | hooks, first frame, length | ~16 pairs to see a 5-point change in stayed-to-watch (assumed spread; recompute after ~20 logged reels) |
| YouTube "Video A/B testing" (2-3 cuts of one Short) | hooks, length | announced 23 Sep 2026, not live yet |
| Alternating reels A, B, A, B | story kind, music level, captions | ~40 per variant: slow; use only for big questions |
| Regression over the whole log | background learning | needs the features files |

Never compare "before a change" with "after" without a control running at the same time (algorithm shifts and
festivals look like effects). Views alone are effectively untestable (~230 reels per variant for a 30% lift).

Variants are made with switches, not code edits: `MYTH_FX_OFF=glow,motion` (or `all`) turns the 30 Nov 2026 picture
upgrades off; `MYTH_EXPERIMENT=<id> MYTH_VARIANT=A|B` is recorded in the features file.

## 3. Log

One file per experiment in `experiments/` (copy `TEMPLATE.yaml`), written BEFORE posting: hypothesis, one variable,
variants, ONE primary metric, planned number of pairs, stop rule, and an AI-judge score per variant (logged before
posting; after ~30 reels keep the judge only if its scores track the real numbers). Results rows in `results.csv`
carry `--notes "exp=<id> pair=<n> variant=<A|B>"`; `results.py compare experiments/<id>.yaml` reads them.

## 4. Decide

- One primary metric, chosen before posting.
- **Ship** a variant when P(it beats the other) >= 90% at the planned sample size; **reject** at <= 10%;
  otherwise inconclusive: keep the simpler version.
- A "big win" from fewer than ~30 reels must be repeated before it becomes a rule (winner's curse: Kohavi et al.).
- Every playbook rule is reviewed after 90 days, or sooner if two results point the other way.
- Once a month: pool every test on the same variable, update `PLAYBOOK.md`, and say in the handoff what changed.
