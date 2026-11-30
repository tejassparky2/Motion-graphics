# Playbook: every rule with its evidence

Started 30 Nov 2026. A rule here is a hypothesis until our own numbers support it. Each rule says where it came from,
how sure we are, when to review it, and what result would drop it. `source: external` = from research or another
channel, not yet tested on ours. Evidence grades follow the research report: Strong / Medium / Weak / Ours / Inference.

| # | Rule | Since | Evidence | Confidence | Review by | Drop it if |
|---|---|---|---|---|---|---|
| 1 | Title = ONE impossible-sounding claim that is literally in a named text | 9 Nov 2026 | Ours: 4 reels with such claims got 17-27K in 1-3 days; the soft-claim reel got 251 (7 data points). Curiosity / minimally-counterintuitive research (Medium-Weak) | medium | 28 Feb 2027 | a paired test of claim vs soft title shows no difference in stayed-to-watch |
| 2 | Shadow-puppet look for Hindi | 7 Nov 2026 | Ours: all winners were puppets; but Shani (puppets) got 36 views. Look alone is not enough | low | 28 Feb 2027 | look-vs-look data says otherwise |
| 3 | Kid-clear script: one short sentence per line, max 3 names, explain every hard word | 9-12 Nov 2026 | Owner feedback; working memory ~4 chunks (Cowan 2001, Strong) | medium | 28 Feb 2027 | - (keep; clarity) |
| 4 | Length 60-80 s (scripts drifted to 100-114 s since video 25) | 12 Nov 2026 | SnapUGC: watch % falls with length (Medium); our winners 65-103 s | low | test: same story ~70 s vs ~105 s | the longer cut wins on stayed-to-watch AND average % viewed |
| 5 | Say the exact question the reel answers within 3-5 s | 30 Nov 2026 | source: external. Information-gap theory (Loewenstein 1994), "almost know" curiosity peak (Kang 2009, Medium). Our winners did NOT do this | low | experiment 2026-12-01_hook-question | the paired test is inconclusive or negative |
| 6 | Answer the hook inside the reel (no unresolved "open loop") | 30 Nov 2026 | source: external. Zeigarnik memory effect failed a 2025 meta-analysis (Strong against) | medium | 31 Mar 2027 | - |
| 7 | One "guess" prompt before the reveal, one awe beat, a real story change every 8-15 s | 30 Nov 2026 | source: external. Prediction-then-surprise (Brod 2018, Weak-Medium); awe and sharing (Berger & Milkman 2012, Medium); event boundaries (Zacks 2007, Medium) | low | 31 Mar 2027 | no lift across the log |
| 8 | Ending: a two-sided question with no "wrong religion" answer + invite comments | 9 Nov 2026 | Ours: Jarasandha (yes/no ending) 64 comments vs 9-24. Moderate controversy (Chen & Berger 2013, Medium) | medium | 28 Feb 2027 | - |
| 9 | Never use anger at other groups, never "your belief is wrong"; myth-busts say "the original text says X, later retellings added Y" | 30 Nov 2026 | Out-group words raise sharing ~67% per word (Rathje 2021) but BNS s.299; clickbait lowers trust (Mukherjee 2022) | high | - | never |
| 10 | No framing held over ~2.6 s (camera_beats) | 14 Nov 2026 | Owner ("feels slow"). Camera cuts inside one action don't refresh attention (Zacks): story changes carry pacing, cuts are only a floor | medium | 31 Mar 2027 | - |
| 11 | Calm sound: sparse sfx >= 8 s apart, tanpura bed -21 dB | 8 Nov 2026 | Owner; music/sfx can hurt comprehension (Moreno & Mayer 2000, Medium) | high | - | - |
| 12 | Audio: -14 LUFS, true peak <= -2 dBTP, AAC 48 kHz | 30 Nov 2026 | YouTube measured at -14 LUFS (Medium); YouTube spec 48 kHz (Strong) | high | - | - |
| 13 | Picture: BT.709 tags, per-reel cloth and camera grammar, smooth flicker, moving grain, light wrap, puppet inertia + breathing | 30 Nov 2026 | Craft + YouTube spec + "templated content" policy (Strong for policy). Visual polish is weakly linked to watch time (SnapUGC 0.07-0.31) | medium | test with MYTH_FX_OFF=all on a paired reel | no difference AND the owner prefers the old look |
| 14 | "After death / what happens to me" topics do well | 22 Nov 2026 | NO numbers in any file. Self-reference effect (Strong); the "fear of death" theory failed replication | low | after 3 after-death reels with readings | they sit at or below the median |
| 15 | Kannada reels: own Yakshagana pictures, not the Hindi pictures re-voiced | 12 Nov 2026 | Ours: 0-121 views on a 0-follower account; not tested whether the cause was the account or duplication | low | when a Kannada reel's impressions are known | impressions are normal and stayed-to-watch is low |
| 16 | Write numbers and English names in Devanagari/Kannada script in voice lines | 30 Nov 2026 | IndicF5 sizes output from byte counts and drops words in mixed-script lines (Weak, one benchmark) | medium | - | - |
