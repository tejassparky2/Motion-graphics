#!/usr/bin/env python3
"""Quality gates for a mythology reel (30 Nov 2026, research report "Mythology reels growth research"): measurable
checks before posting, whose numbers also go into the R&D log (render_myth writes them into the reel's features file).

  python -I -X utf8 channels/mythology/qc.py script <video> [--lang hi]   # lint the script before voicing
  python -I -X utf8 channels/mythology/qc.py file <video.mp4> [--cambi]   # loudness, true peak, colour tags, banding

Script lint (warnings, not a hard stop; each rule says where it comes from). These are rules UNDER TEST, not proven
for this channel: our three best reels (Lakshman Rekha, Jarasandha, Mandhata) broke the hook and question rules, so
the R&D log decides whether they stay (rnd/PLAYBOOK.md).
  length      the estimated length against our own 60-80 s rule (kid-clear rules; watch % falls with length, SnapUGC)
  hook        line 1 must fit in ~4.5 s (stake hook rule) and be one sentence
  question    a spoken question in the first 3 lines (curiosity needs a specific gap, Loewenstein 1994; Kang 2009)
  roman       Roman letters or digits in a Hindi/Kannada line (IndicF5 skips/garbles mixed-script text: write them in
              Devanagari/Kannada script)
  long line   a line over ~90 characters (one short whole sentence per line)
  ending      the last line asks a question and invites a comment
File checks (hard limits marked !!):
  integrated loudness -14 +-1 LUFS; true peak <= -1.0 dBTP (!!); audio 48 kHz; BT.709 colour tags; 1080x1920 or
  1920x1080; optional CAMBI banding score (libvmaf; 0 = no banding, >5 is visible) on 1 frame a second.
"""
import importlib.util
import json
import os
import re
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [HERE, os.path.dirname(os.path.dirname(HERE))]   # the video modules import scenes, poster, motion

CHARS_PER_S = {"hi": 16.2, "kn": 15.3}      # measured on all past timelines (30 Nov 2026): 16.0-16.6 hi, 13-16 kn
GAP_S = 0.45


def _load(name):
    spec = importlib.util.spec_from_file_location(f"qc_{name}", os.path.join(HERE, "videos", f"{name}.py"))
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def lint_script(name, lang="hi"):
    lines = _load(name).SCRIPTS[lang]
    cps = CHARS_PER_S.get(lang, 13.0)
    texts = [ln["text"] for ln in lines]
    est = sum(max(0.8, len(t) / cps) + ln.get("gap", GAP_S) for t, ln in zip(texts, lines))
    warn = []
    if est > 85:
        warn.append(f"length: ~{est:.0f} s estimated, over our 60-80 s rule (cut side facts, not steps)")
    hook = texts[0]
    if len(hook) / cps > 4.5:
        warn.append(f"hook: line 1 is ~{len(hook) / cps:.1f} s; keep the stake in <= 4.5 s")
    if len(re.findall(r"[।.!?]", hook.strip()[:-1])) > 0:
        warn.append("hook: line 1 has more than one sentence")
    if not any("?" in t for t in texts[:3]):
        warn.append("question: no spoken question in lines 1-3 (say the exact question the reel will answer)")
    for ln in lines:
        if re.search(r"[A-Za-z0-9]", ln["text"]):
            warn.append(f"roman: {ln['id']} has Roman letters/digits: {ln['text'][:50]}")
        if len(ln["text"]) > 90:
            warn.append(f"long line: {ln['id']} is {len(ln['text'])} characters")
    end = texts[-1]
    if "?" not in end and not any("?" in t for t in texts[-2:]):
        warn.append("ending: the last lines ask no question")
    if not re.search(r"कमेंट|ಕಾಮೆಂಟ್", " ".join(texts[-2:])):
        warn.append("ending: no comment invitation in the last two lines")
    return dict(est_length_s=round(est, 1), lines=len(lines), hook_chars=len(hook), warnings=warn)


def _probe(path):
    out = subprocess.run(["ffprobe", "-v", "error", "-show_streams", "-show_format", "-of", "json", path],
                         capture_output=True, text=True, check=True).stdout
    return json.loads(out)


def loudness(path):
    p = subprocess.run(["ffmpeg", "-hide_banner", "-nostats", "-i", path, "-map", "0:a:0", "-af",
                        "ebur128=peak=true", "-f", "null", "-"], capture_output=True, text=True)
    tail = p.stderr[p.stderr.rfind("Summary:"):]
    num = lambda pat: float(re.search(pat, tail).group(1)) if re.search(pat, tail) else None
    return dict(lufs=num(r"I:\s*(-?[\d.]+) LUFS"), lra=num(r"LRA:\s*(-?[\d.]+) LU"),
                true_peak_db=num(r"Peak:\s*(-?[\d.]+) dBFS"))


def cambi(path, fps=1):
    """Netflix CAMBI banding score (no reference needed; the video is given as its own reference)."""
    path = os.path.abspath(path)
    folder = os.path.dirname(path)
    log = os.path.join(folder, "_cambi.json")
    p = subprocess.run(["ffmpeg", "-hide_banner", "-loglevel", "error", "-i", path, "-i", path, "-lavfi",
                        f"[0:v]fps={fps}[a];[1:v]fps={fps}[b];[a][b]libvmaf=feature=name=cambi:log_fmt=json:"
                        "log_path=_cambi.json", "-f", "null", "-"],
                       capture_output=True, text=True, cwd=folder)      # a relative log path: no escaping trouble
    try:
        d = json.load(open(log))
        os.remove(log)
        vals = [f["metrics"].get("cambi") for f in d.get("frames", []) if "cambi" in f.get("metrics", {})]
        return dict(cambi_mean=round(sum(vals) / len(vals), 2), cambi_max=round(max(vals), 2)) if vals else {}
    except Exception:
        return dict(cambi_error=p.stderr[-200:])


def measure(path, with_cambi=False):
    info = _probe(path)
    v = next((s for s in info["streams"] if s["codec_type"] == "video"), {})
    a = next((s for s in info["streams"] if s["codec_type"] == "audio"), {})
    out = dict(duration_s=round(float(info["format"]["duration"]), 2), size_mb=round(int(info["format"]["size"]) / 1e6, 1),
               width=v.get("width"), height=v.get("height"), color_space=v.get("color_space"),
               color_primaries=v.get("color_primaries"), color_transfer=v.get("color_transfer"),
               audio_hz=int(a.get("sample_rate", 0) or 0), audio_kbps=round(int(a.get("bit_rate", 0) or 0) / 1000))
    if a:
        out.update(loudness(path))
    if with_cambi:
        out.update(cambi(path))
    fails, warns = [], []
    if out.get("true_peak_db") is not None and out["true_peak_db"] > -1.0:
        fails.append(f"true peak {out['true_peak_db']} dBTP > -1.0")
    if out.get("lufs") is not None and abs(out["lufs"] + 14) > 1.0:
        warns.append(f"loudness {out['lufs']} LUFS (aim -14)")
    if a and out["audio_hz"] != 48000:
        warns.append(f"audio {out['audio_hz']} Hz (YouTube spec 48 kHz)")
    if out["color_space"] != "bt709":
        warns.append(f"colour tags {out['color_space']}/{out['color_primaries']}/{out['color_transfer']} (want bt709)")
    if (out["width"], out["height"]) not in ((1080, 1920), (1920, 1080)):
        warns.append(f"size {out['width']}x{out['height']}")
    if out.get("cambi_max", 0) > 5:
        warns.append(f"banding: CAMBI max {out['cambi_max']} (> 5 is visible)")
    out["fails"], out["warnings"] = fails, warns
    return out


def main():
    if len(sys.argv) < 3 or sys.argv[1] not in ("script", "file"):
        print(__doc__)
        sys.exit(2)
    if sys.argv[1] == "script":
        lang = sys.argv[sys.argv.index("--lang") + 1] if "--lang" in sys.argv else "hi"
        r = lint_script(sys.argv[2], lang)
        print(f"{sys.argv[2]} ({lang}): ~{r['est_length_s']} s, {r['lines']} lines, hook {r['hook_chars']} characters")
        for w in r["warnings"]:
            print("  warn:", w)
        print("  ok" if not r["warnings"] else f"  {len(r['warnings'])} warning(s)")
        return
    r = measure(sys.argv[2], "--cambi" in sys.argv)
    for k, v in r.items():
        if k not in ("fails", "warnings"):
            print(f"  {k}: {v}")
    for f in r["fails"]:
        print("  !!", f)
    for w in r["warnings"]:
        print("  warn:", w)
    sys.exit(1 if r["fails"] else 0)


if __name__ == "__main__":
    main()
