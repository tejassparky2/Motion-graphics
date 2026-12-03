# Mythology channel: handoff for the next session (A to Z)

Written 30 Nov 2026 for another Claude session that will work in the same `shorts research` folder (owner: "my other
session also gonna work on this folder so push and write everything you know we done a-z so it knows all and
continues"). Read this first, then `README.md` in this folder (the full rule book and history), then the memory
notes the app loads for this folder (`mythology-channel`, `kid-clear-script-rules`, `hooks-impossible-to-believe`,
`delete-videos-after-drive`, `best-quality-renders`, `no-download-until-told`).

## 1. Where everything is

| What | Where |
|---|---|
| Code (this branch) | `<shorts research>\Motion-graphics-myth` = a git worktree of `Motion-graphics`, branch `ccr-56282fe5-evehq4-mythology`, remote `tejassparky2/Motion-graphics` (PUBLIC repo) |
| Channel code | `Motion-graphics-myth\channels\mythology\` (`videos\<story>.py`, `scenes_<story>.py`, `<story>_cast.py`) |
| Other checkout | `<shorts research>\Motion-graphics` is the shared checkout on the Hinglish branch: never switch its branch, never make myth videos there |
| Renders, scripts, upload sheets | `<shorts research>\myth_out\` (`SCRIPT_VIDEO<n>_<NAME>.md`, `<story>_hi_upload_sheet.md`, `upload_<story>_hi\`, `posting_calendar.json`, `POSTING_SCHEDULE.md`, logs) |
| Assets, voice references | `<shorts research>\myth_assets\` (never in the repo) |
| Frames, silent renders, voice takes | `Motion-graphics-myth\build\mythology\` (`tts\` holds the voice takes: keep them) |
| Python | `<shorts research>\.venv-research\Scripts\python.exe -I -X utf8` (never bare `python`: it is the Windows Store stub and hangs) |
| Drive | Google Drive for desktop, the owner's NEW account mounted as `I:` (`I:\My Drive\Mythology reels\`). H: is the old full account. If I: is missing, start it: `C:\Program Files\Google\Drive File Stream\launch.bat`, wait ~30 s |
| Old chat (6-14 Nov) | `<shorts research>\chat_transcript_mythology_old_account.md` (private, gitignored): grep it for any detail not written here |
| This chat (15-30 Nov) | recovered the folder after the account move, then made videos 27 and 28 |

## 2. The owner's standing rules (short; README has the words and dates)
- **Scripts are auto-approved** ("Always auto approved"): write, voice, render and deliver; still send the script file.
- **One video at a time**, Hindi first. Recent requests are **Hindi only** ("make only 1 hindi short for today").
  Kannada (channel "Namma Purana") only when asked; Kannada reels are drawn in **Yakshagana** (`yaksha_kit.py`,
  `scenes_<story>_yk.py`), never the Hindi pictures with new audio (that got 0 views).
- **Hook** = the biggest stake as cause + result in one sentence (<= 4.5 s), impossible-sounding but true to the text.
  No "सोचो..." opener, no first-person narration, no moral-lesson/sermon stories, no well-known stories.
- **Kid-clear**: a 5-year-old must follow it. One short whole sentence per script line (no commas between subject and
  verb, no "..." inside a line), max 3 named people (everyone else is a role), every hard word explained once
  ("श्राप, यानी बद्दुआ"), a mid-story question, a callback line, a two-sided ending question + "कमेंट में बताओ".
- **Vary the story kind and the text** (curses/boons, sages vs gods, child geniuses, nature origins, love, justice,
  time, strange bodies; Mahabharata, Ramayana, Puranas, Upanishads). Never two of one kind in a row. A Ramayana twist
  must come from a Ramayana, never from the Mahabharata's retelling.
- **What works** (owner's analytics): one impossible claim in the title, shadow puppets, and "what happens to ME"
  topics (after death: the Garuda Purana reels and video 28). Myth-busts ("not in Valmiki") also did well.
- **Look**: Togalu Gombeyaata leather shadow puppets drawn in code, short **Hindi** labels (not English), a colour per
  place, close shots at turning points. **No framing held over ~2.6 s** (`camera_beats.camera()` in every draw(),
  checked by `pacing_check.py`).
- **Calm sound**: only conch/bell/shimmer/damaru/hit, >= 8 s apart (`render_myth.calm_sfx`), never over a word.
- **Voice**: Hindi = Aman (IndicF5, tempo 1.05 in `channel.py`: this file said 1.15 until 30 Nov 2026; every past
  timeline measures 16.0-16.6 characters a second, so 1.05 is what was used; studio chain v3). Kannada = voice D (`design_aman_orig_s11` via IndicF5,
  natural speed, never time-stretched). Clone nobody new; always ask for consent.
- **Best quality** masters (x264 crf 14, BT.709 tags, AAC 320k 48 kHz, true peak <= -2 dBTP since 30 Nov 2026;
  1080x1920; long videos 1920x1080) + a phone copy under 29 MB.
- **Always move finished videos to Drive and delete the PC copies** (master, upload-folder copy, phone copy, the
  `build\...\*_silent.mp4`) after `cmp` proves the Drive copy identical. Send the phone copy first.
- **Posting times** (`post_times.py`): Mon-Sat Instagram 6:00 PM / YouTube 7:30 PM, Sun 12:00 / 12:30 PM, one reel a
  day. Long videos: own calendar `hi-long`, Sundays, YouTube only.
- **Public repo**: never commit chat files, keys (`.env`), downloaded videos, voice recordings. Commit messages end with
  `Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>`. Pull (rebase) before every push.
- **No downloads** of new tools/models until the owner says "download". No logins, no passwords.
- Religion: respectful and honest; name the text and chapter in the module docstring; say when versions differ.

## 3. Making one short, step by step (what videos 27 and 28 did)
All commands from `<shorts research>`; `PY=./.venv-research/Scripts/python.exe`; `M=Motion-graphics-myth/channels/mythology`.

1. **Pick the topic** (section 2 rules + the done list in section 5). Check the facts (sacred-texts.com blocks
   fetching; Wikipedia works) and put book/chapter facts in the module docstring.
2. **Write `videos/<story>.py`**: copy `videos/panchagni.py`. `SCRIPTS = {"hi": [dict(id="p01", text=...), ...]}`
   (ids unique per video; `gap=G` after a beat), `METADATA` (Hinglish titles/caption/description in English
   letters, hashtags, pinned comment, sources), `draw()`/`sfx()` delegating to `scenes_<story>.py`.
   Also `KIND = "curse"` (story kind), `SOURCE_TEXT = "Mahabharata 15.32-33"`: they go into the R&D log.
   **Lint the script**: `$PY -I -X utf8 $M/qc.py script <story>` (length vs 60-80 s, hook <= 4.5 s, a question by
   line 3, Roman letters/digits that IndicF5 garbles, long lines, the ending). Warnings, not a hard stop.
3. **Voice in the background** (GPU, ~10 min for 30 lines; waits if the GPU is busy):
   `$PY -I -X utf8 $M/voice_all.py <story> --langs hi > myth_out/voice_<story>.log 2>&1`
   It runs Whisper-medium retakes at the end. Flags are mostly spellings (ऋषि as रुशी, dh as d, names split).
   For a line that is really unclear: `$PY -I -X utf8 $M/fix_line.py <story> hi <id> --takes 4` (Whisper turbo
   picks the clearest take).
4. **Write `scenes_<story>.py`**: copy `scenes_panchagni.py` or `scenes_nahusha.py` (same skeleton: FIRST, CUES with
   cue words from the line text, shot functions, LABELS, SHOTS with zoom/focus/place tint, draw(), sfx()).
   Dry contact sheet before the voice is done:
   `MYTH_DRY=1 $PY -I -X utf8 $M/render_myth.py --video <story> --lang hi --sheet 3.0`
   (writes `build/mythology/<story>_hi_sheet.png`); single frames: `--still 39.0`. Look at it and fix.
5. **Render** (check free RAM first: 12 workers ran out of memory with ~6 GB free; 6 workers is safe):
   `RENDER_WORKERS=6 $PY -I -X utf8 $M/render_myth.py --video <story> --lang hi > myth_out/render_<story>_hi.log 2>&1`
   (~5-10 min; the 30 Nov 2026 upgrades add ~30% render time). The render also writes
   `myth_out/rnd/features/<story>_hi.json` (what it used + QC numbers). Check `$PY -I -X utf8 $M/qc.py file
   myth_out/<story>_hi.mp4` (true peak <= -1 dBTP is a hard limit; add `--cambi` for a banding score).
   Then `$PY -I -X utf8 $M/pacing_check.py myth_out/<story>_hi.mp4` (must say 0 framings over 3 s) and
   `$PY -I -X utf8 $M/render_myth.py --video <story> --lang hi --check` (Whisper per line).
6. **Finish**: `$PY -I -X utf8 $M/finish.py <story> hi <number>` makes the cover (frame at 2.6 s; `--cover-at`),
   the phone copy, `upload_<story>_hi\UPLOAD_VIDEO<n>_...md`, books the next free posting day, rewrites
   `POSTING_SCHEDULE.md` and copies everything to `I:\My Drive\Mythology reels\Video <n> <Name> Hindi`.
   If the owner wants it "today" after today's slot has passed, finish.py books tomorrow: move it by hand in
   `posting_calendar.json`, the sheet's "When to post" line and `POSTING_SCHEDULE.md` (local + Drive), as video 28
   did (Sunday evening: Instagram 7:30 PM, YouTube 8:00 PM, because viewers peak 8-9 PM every day).
7. **Deliver**: send the phone copy and the script file to the owner; `cmp` the Drive copies against the PC files;
   delete the PC videos and `build/mythology/<story>_hi_silent.mp4`; commit the three code files and push.
8. Add a line about the new video to the `mythology-channel` memory note (topic, file names, date) so nobody repeats it.
9. **Readings**: ask the owner for the Studio / Instagram numbers at 24 h, 72 h and 7 d (stayed-to-watch % and the
   Instagram 3 s skip rate matter most) and log them: `$PY -I -X utf8 $M/results.py add <story> --platform yt
   --age 24h --views ... --stayed ...`. `results.py due` lists the missing readings. See section 8.

## 4. Reusable puppets and helpers (import them; don't redraw)
- People: `scenes_kaikeyi`: `rama`, `dasha`, `bharata`, `kekaya` (turbaned king), `fig(cr, RIG, key, t, x, s, ...)`
  for any `man()` rig; `scenes_lakshman_rekha`: `sita`, `lakshmana`, `forest`; `scenes_six_a.kacha` (young
  student); `scenes_six_c.agastya` (sage; moods calm/smile/drink/angry); `scenes_bhrigu.sage(cr, t, "rishi"|"khag"|
  "shukra"|"md", ...)`; `scenes_andhe_ka_putra.bhima` (moods calm/laugh/angry/hurt/shock/smile); `scenes_arjuna.yudh`
  (Yudhishthira); `scenes_mandhata.indra`, `ashvin`; `scenes_ravana.rv` (Ravana); `scenes_dharmavyadha.kau_sit`
  (seated sage); `DV.HUS` (villager); `nahusha_cast.NAHUSHA` + palanquin `nh_palki`; `jatayu_cast`,
  `manthara_cast`, many more `*_cast.py` (grep `register("`).
- Creatures: `scenes_ruru.snake` + `spine_coil` (leather snake), `scenes_nahusha.Wrap` (a python coiled round a
  standing puppet), `scenes_nahusha.python_rest`, Jatayu, Garuda (`scenes_snake_tongue`).
- Sets/props: `scenes_snake_tongue.heaven(gate=False)` (heaven; the gate arch covers thrones), `md_throne`,
  `lr_palace`, `lr_hut`, `mt_city`, `dv_tree`, `tree`, `c6_crop_green/dry`, `c6_plate`, `cradle`, `av_swaddle`,
  `sun`, `moon`, `rr_lcloud`, `scenes_manthara.ground/puffs/dots_path`.
- Effects: `scenes_mrityu.soul` (a soul-light), `scenes_six_c.rain`, `scenes_lakshman_rekha.sparkle`,
  `scenes_mandhata.lights/warm/aura`, `scenes_jarasandha.glow/red_ring`, `scenes_jayadratha.flash_at/tint`,
  `scenes_hanuman_curse.qmark`, `scenes_ashtavakra2.label` (Hindi label anywhere) and `hcard` (big + small card).
- Gotchas: the Hindi font has no "→" (shows a box: write "से"); things drawn in a shot's `ui` sit inside the camera
  zoom, so keep them away from the edges and the top label (y=330); white strokes vanish on the pale cloth (use
  dark ink colours); `sun`/`moon` sprites need scale ~0.6+ to read; puppets near the ground need shot zoom ~1.2-1.3
  with focus y ~1760 so they fill the frame; Whisper writes कैकेयी as "कहके" (write "कैकई" for the voice).

## 5. Done list (don't repeat these topics)
Shorts (Hindi; Kannada Yakshagana versions for 1-24 only): 1 Kakudmi (time in Brahmaloka), 2 Brahma hides the calves,
3 Jarasandha, 4 Bali and Vamana, 5 Ravana lost twice, 6 Kaikeyi villain? (rejected), 7 Lakshman Rekha not in Valmiki,
8 the king who got pregnant (Mandhata), 9 Jayadratha and the hidden sun, 10 Arjuna draws his sword on Yudhishthira,
11 Ruru gives half his life, 12 the butcher who taught a sage (rejected), 13 Ganesha's head and Shani, 14 Garuda
Purana after death, 15 Hanuman forgot his powers, 16 Ashtavakra (remade as ashtavakra2), 17 Kumbhakarna's sleep,
18 Amba/Shikhandi, 19 "andhe ka putra andha" myth-bust, 20 Shabari's berries myth-bust, 21 Krishna Ranchhod,
22 Death who wept, 23 Bhrigu kicks Vishnu, 24 why snakes' tongues split, 25 Manthara's motive, 26 Jatayu,
27 Nahusha becomes a python (Udyoga 11-17, Vana 178-181), 28 the soul returns as rain (Chandogya 5.3-5.10),
29 Samba's prank, the iron club and the arrow that struck Krishna (Bhagavata 11.1, 11.30; 112 s, every step
explained). Made but REJECTED, not posted: King Nimi in your eyelids (`nimi.py`, owner 1 Dec 2026: "Not good story
na well explained"): the research list's scores are not the owner's taste; clarity beats the 60-80 s rule.
30 Ekalavya: the clay guru, seven arrows in the dog's mouth, the thumb (Adi Parva, Ganguli 133/134; 107 s).
Rejected and not posted: Gandhari's 101 pots. Long videos (landscape, Hindi): Long 1 Six Stories (also Kannada),
Long 2 Yamlok Yatra (Garuda Purana), Long 3 Uttar Kand ("Ramayan ke baad kya hua?").

## 6. State on 30 Nov 2026 and open items
- Last posted/booked: video 28 on Sun 22 Nov (tonight-slot by hand). **Nothing is booked after 22 Nov**: the next
  `finish.py` books the next free day from now.
- Long 3's Drive `cover.jpg` was a code placeholder waiting for the owner's ChatGPT PNG (prompt in
  `myth_out/THUMBNAIL_PROMPT_LONG3.md`); check Drive / ask before redoing it.
- Kannada versions of videos 25-28 were not made (the owner asked for Hindi only). Hindi channel name still open.
- Ideas not used yet in the "after death / about me" family the owner likes: Kaliyuga's end and Kalki (Vishnu Purana
  4.24, Bhagavata 12.2; versions differ on lifespans, say so), Nachiketa was used inside Long 1 (don't redo),
  Yayati falls from heaven when his merit runs out (used inside Long 1), Savitri and Yama (well known: needs a twist).

## 7. Two sessions in one folder
- Both use this one worktree and branch: **pull --rebase before you start and before every push**, commit small,
  never `git stash` bare (the stash is shared), never force-push.
- Don't edit the same files at the same time: a new video's files are its own (`videos/<story>.py`,
  `scenes_<story>.py`, `<story>_cast.py`); shared ones (`README.md`, `finish.py`, `post_times.py`, `puppet_core.py`,
  `camera_beats.py`, this file) need a pull first.
- One GPU (4 GB RTX 3050) and 16 GB RAM: `voice_all.py` waits while the GPU is busy; don't run two renders at once
  (or use RENDER_WORKERS=4 each). Check `nvidia-smi` and free RAM.
- `myth_out/posting_calendar.json` is shared: re-read it right before booking so two videos don't take one day.

## 8. Upgrades and the R&D loop (30 Nov 2026)
The owner asked for deep research on improving the reels, then "Yes apply all keep improving". The report is
`<shorts research>
`<shorts research>\reports\Mythology reels growth research.md` (notes, including 40 verified unused story candidates,
in `research_notes\Mythology reels growth research\story_selection.md`). Applied the same day, no downloads:
- **Picture** (`puppet_core.py`, `camera_beats.py`): a different cloth per reel (seams, creases, stains from the
  reel's name; was one fixed cloth in every reel), a camera grammar per reel (4 patterns; was always wide / left /
  right), smooth lamp flicker, grain that never repeats, a light wrap at dark edges next to bright cloth, and puppet
  life: inertia (limbs trail a moving puppet and swing through when it stops), a slow breath and rod tremble.
  `pc.pose(t, keys)` = `keyed()` with anticipation (a small counter-move before each move): use it for limbs, heads
  and bodies in new scenes; keep `keyed()` for alpha/scale/progress. `pc.voice_open(tl, t)` = 0..1 narration
  loudness for a jaw or nod. Every upgrade can be switched off: `MYTH_FX_OFF=cloth,grain,flicker,glow,motion,audio`
  or `all` (the old look, for A/B tests).
- **Sound** (`motion/audio.py`, `render_myth.py`): a true-peak limiter at -2 dBTP instead of the soft clip that
  printed "Possible clipped samples" in four render logs; AAC 48 kHz 320k.
- **Encode**: BT.709 conversion and tags, x264 aq-mode 3 (fewer bands on dark cloth).
- **Measurement**: `qc.py` (script lint + file checks), `results.py` (results log; the 13 old screenshot readings are
  in it), `rnd/README.md` (the loop), `rnd/PLAYBOOK.md` (every rule with evidence, confidence, review date and what
  would drop it), `rnd/experiments/` (template + the first proposed test, hook question vs claim only).
- **Not done (needs the owner's approval)**: the YouTube Analytics / Instagram API sign-in for a daily pull; Rhubarb
  lip sync; IndicWhisper for Kannada checks; LivePortrait / an image model for painted faces. Ask before any of them.
- Findings to remember: our scripts drifted to 100-114 s against the 60-80 s rule (qc.py warns); the "after death
  did well" belief has no numbers; YouTube's stayed-to-watch % is only in Studio (screenshots), Instagram's 3 s skip
  rate is in its insights.

