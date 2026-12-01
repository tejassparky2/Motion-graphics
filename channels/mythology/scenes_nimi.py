"""Scenes for videos/nimi.py: King Nimi, who chose to live in everyone's eyelids (Bhagavata 9.13, Vishnu Purana 4.5),
in Togalu Gombeyaata shadow puppets drawn in code. Frame 0 is the claim itself: a huge eye with a crowned king's head
glowing in its pupil, blinking. Short Hindi labels, a colour per place (palace gold, curse red, heaven blue), the
eye comes back as the callback.

Respect: Nimi and Vasishtha are both dignified (the curse is shown as anger and light, not violence); souls are soft
golden lights (scenes_mrityu.soul); the gods are Indra's puppet with lights.

Shot list (line: what is on the screen)
  e1   HOOK (n01): a giant eye blinking; a crowned head glows in the pupil
  e2   (n02) the eye shut and open; red question marks
  e3   (n03-04) King Nimi at the sacred fire
  e4   (n05-06) Nimi bows to his guru; the guru points away to Indra (far, blurred)
  e5   (n07-08) Nimi thinks; other priests sit at the fire, which grows
  e6   (n09-10) the guru returns, furious; a red flash and ring round Nimi
  e7   (n11-12) Nimi curses back; both bodies fall away, two soul-lights rise
  e8   (n13) Nimi's body on a bed among oil pots, his soul-light above it
  e9   (n14) the gods arrive in light and offer the body back
  e10  (n15) GUESS: the soul-light alone, a big red "?"
  e11  (n16-17) AWE: "not a body": eyes open all over the cloth, lights fly into them
  e12  (n18) every eye blinks together; "Vishnu Purana"
  e13  (n19) a plaque: निमेष = पलक झपकना
  e14  (n20) a glowing cradle: Nimi's line, Janaka, Sita
  e15  CALLBACK (n21): the hook's eye again
  e16  (n22) two plaques: body back / live in the eyes, a red ring alternating
"""
import math

import camera_beats
import puppet_core as pc
import lrekha_cast  # noqa: F401  (lr_palace)
import puppet_cast  # noqa: F401  (cradle, altar)
import ranchhod_cast  # noqa: F401  (rc_eye, rc_eye_shut, rc_bed)
from channel import SFX_KEEP, SFX_MIN_GAP
from poster import clamp, ease, prog
from puppet_core import prop
from scenes_ashtavakra2 import hcard, label
from scenes_bhrigu import sage
from scenes_hanuman_curse import qmark
from scenes_jarasandha import INK, RED, glow, motes, red_ring
from scenes_jayadratha import flash_at, tint
from scenes_kaikeyi import dasha
from scenes_lakshman_rekha import sparkle
from scenes_mandhata import indra, lights, warm
from scenes_mrityu import soul
from scenes_nahusha import G
from scenes_ruru import fire
from shots import T

MISSES = set()

FIRST = {"e1": "n01", "e2": "n02", "e3": "n03", "e4": "n05", "e5": "n07", "e6": "n09", "e7": "n11", "e8": "n13",
         "e9": "n14", "e10": "n15", "e11": "n16", "e12": "n18", "e13": "n19", "e14": "n20", "e15": "n21",
         "e16": "n22"}

CUES = {
    "e1": (("P", "n01", "पलक", 0.25, (("t0", 0.3),)), ("M", "n01", "मरा", 0.65, (("P", 0.5),)),
           ("R", "n01", "राजा", 0.8, (("M", 0.3),))),
    "e2": (("K", "n02", "कैसे", 0.85, (("t0", 0.6),)),),
    "e3": (("N", "n03", "निमि", 0.8, (("t0", 0.3),)), ("Y", "n04", "यज्ञ", 0.35, (("N", 0.5),)),
           ("B", "n04", "पूजा", 0.85, (("Y", 0.6),))),
    "e4": (("V", "n05", "वशिष्ठ", 0.5, (("t0", 0.3),)), ("I", "n06", "इंद्र", 0.5, (("V", 0.6),)),
           ("W", "n06", "रुको", 0.9, (("I", 0.5),))),
    "e5": (("J", "n07", "भरोसा", 0.8, (("t0", 0.4),)), ("D", "n08", "दूसरे", 0.3, (("J", 0.5),)),
           ("S", "n08", "शुरू", 0.8, (("D", 0.5),))),
    "e6": (("L", "n09", "लौटे", 0.35, (("t0", 0.2),)), ("A", "n09", "बबूला", 0.8, (("L", 0.4),)),
           ("C", "n10", "श्राप", 0.3, (("A", 0.4),)), ("F", "n10", "गिर", 0.85, (("C", 0.8),))),
    "e7": (("C", "n11", "श्राप", 0.6, (("t0", 0.5),)), ("F", "n11", "गिर", 0.9, (("C", 0.4),)),
           ("X", "n12", "छूट", 0.8, (("F", 0.6),))),
    "e8": (("O", "n13", "तेलों", 0.6, (("t0", 0.4),)),),
    "e9": (("D", "n14", "देवता", 0.45, (("t0", 0.4),)), ("W", "n14", "वापस", 0.85, (("D", 0.6),))),
    "e10": (("Q", "n15", "माँगा", 0.8, (("t0", 0.3),)),),
    "e11": (("N", "n16", "मत", 0.75, (("t0", 0.5),)), ("A", "n17", "आँखों", 0.6, (("N", 0.6),))),
    "e12": (("V", "n18", "विष्णु", 0.15, (("t0", 0.1),)), ("P", "n18", "पलकें", 0.7, (("V", 0.6),))),
    "e13": (("N", "n19", "निमेष", 0.8, (("t0", 0.6),)),),
    "e14": (("V", "n20", "वंश", 0.3, (("t0", 0.3),)), ("S", "n20", "सीता", 0.7, (("V", 0.5),))),
    "e15": (("P", "n21", "पलक", 0.3, (("t0", 0.3),)), ("H", "n21", "वहीं", 0.85, (("P", 0.6),))),
    "e16": (("B", "n22", "शरीर", 0.3, (("t0", 0.6),)), ("A", "n22", "आँखों", 0.6, (("B", 0.4),))),
}


def cue(tl, line, word, frac):
    try:
        return T(tl, line, {"hi": word})
    except (KeyError, ValueError):
        MISSES.add((line, word))
        return T(tl, line, frac)


def cues(tl, shot):
    cache = getattr(tl, "_nm_cues", None)
    if cache is None:
        cache = tl._nm_cues = {}
    if shot not in cache:
        out = {"t0": T(tl, FIRST[shot])}
        for name, line, word, frac, cons in CUES[shot]:
            v = cue(tl, line, word, frac)
            for after, gap in cons:
                v = max(v, out[after] + gap)
            out[name] = v
        cache[shot] = out
    return cache[shot]


# ------------------------------------------------------------------ people, sets, the eye


def nimi(cr, t, x, s=0.78, **kw):
    """King Nimi: the crowned king puppet (Dasharatha's figure, of the same solar line)."""
    kw.setdefault("feet", G)
    return dasha(cr, t, x, s, **kw)


def guru(cr, t, x, s=0.74, mood="calm", **kw):
    kw.setdefault("feet", G)
    return sage(cr, t, "rishi", x, s, mood=mood, **kw)


def palace_glow(cr, t, a=1.0):
    prop(cr, "lr_palace", 540, G + 10, 0.92, alpha=0.75 * a, blur=2)
    glow(cr, 540, G - 520, 540, 0.45 * a)


def blinking(t, times, dur=0.2):
    """Is the eye shut at t? times = when each blink starts."""
    return any(0 <= t - b < dur for b in times)


def eye(cr, t, x, y, s, shut=False, king=1.0, alpha=1.0):
    """The big leather eye (ranchhod_cast's rc_eye); with king > 0 a crowned head glows inside the pupil."""
    if alpha <= 0.01:
        return
    warm(cr, x, y, 260 * s, 0.35 * alpha)
    prop(cr, "rc_eye_shut" if shut else "rc_eye", x, y, s, alpha=alpha)
    if king > 0.01 and not shut:
        soul(cr, t, x, y - 12 * s, 0.9 * s, 0.9 * king * alpha)
        prop(cr, "dasharatha_head", x + 6 * s, y + 18 * s, 0.11 * s, alpha=king * alpha)


def bed(cr, t, x, a=1.0):
    prop(cr, "rc_bed", x, G, 0.9, alpha=a)
    for k, px in enumerate((x - 330, x + 330)):
        prop(cr, "md_medpot", px, G - 170, 0.9, alpha=a)
        lights(cr, t + k, px, G - 170, 60, 4, 0.6 * a, (1.0, 0.85, 0.5), 0.4)


def eyes_field(cr, t, n, open_p, blink_times=(), a=1.0):
    """Eyes all over the cloth (every living being's), opening in turn."""
    spots = [(200, 620), (880, 600), (540, 760), (150, 1000), (930, 980), (360, 1180), (720, 1180), (220, 1450),
             (860, 1440), (540, 1560), (400, 880), (700, 900)][:n]
    for i, (x, y) in enumerate(spots):
        k = prog(open_p, i / max(1, len(spots)) * 0.7, 0.3)
        if k <= 0.01:
            continue
        sh = blinking(t, [b + 0.02 * i for b in blink_times])
        eye(cr, t, x, y, 0.55 + 0.1 * (i % 3), shut=sh, king=0.0, alpha=a * k)


# ------------------------------------------------------------------ the shots


HOOK_BLINKS = (0.9, 2.4, 3.5)


def s_hook(cr, t, tl, t0, t1):
    c = cues(tl, "e1")
    glow(cr, 540, 1150, 700, 0.5)
    k = prog(t, c["M"] - 0.2, 0.5)
    eye(cr, t, 540, 1150, 2.6, shut=blinking(t, HOOK_BLINKS), king=0.35 + 0.65 * k)
    if t > c["R"]:
        sparkle(cr, 556, 1120, 120 * clamp((t - c["R"]) * 3) * clamp(2 - (t - c["R"])), 1.0)
    return dict(flash=flash_at(t, c["R"], 0.25))


def s_how(cr, t, tl, t0, t1):
    c = cues(tl, "e2")
    eye(cr, t, 540, 1150, 2.3, shut=blinking(t, (t0 + 0.4, t0 + 1.6)), king=1.0)

    def ui(cr_):
        for k, (x, y, sz) in enumerate(((210, 820, 150), (870, 800, 180))):
            qmark(cr_, t, c["K"] - 0.4 + 0.25 * k, x, y, sz)
    return dict(ui=ui)


def s_fire(cr, t, tl, t0, t1):
    c = cues(tl, "e3")
    palace_glow(cr, t)
    big = 1.0 + 0.4 * prog(t, c["B"] - 0.3, 0.6)
    fire(cr, t, 720, G, big)
    nimi(cr, t, 330, 0.8, front=(-1.4, -0.5) if t > c["Y"] else (-0.32, -0.55), hits=[(c["Y"], 0.4)])
    return {}


def s_guru(cr, t, tl, t0, t1):
    c = cues(tl, "e4")
    palace_glow(cr, t)
    bow = prog(t, c["V"] - 0.2, 0.4) * (1 - prog(t, c["I"] - 0.3, 0.4))
    nimi(cr, t, 300, 0.78, rot=0.18 * bow, front=(-0.9, -0.9), hits=[(c["V"], 0.3)])
    point = t > c["I"] - 0.2
    guru(cr, t, 720, 0.76, mood="calm", flip=True, front=(1.4, 0.3) if point else (-0.32, -0.55),
         hits=[(c["I"], 0.5), (c["W"], 0.3)])
    if point:                                              # Indra, far away and blurred, where the guru points
        a = prog(t, c["I"] - 0.1, 0.5)
        lights(cr, t, 960, 900, 180, 8, 0.7 * a)
        indra(cr, t, 960, 0.5, feet=G - 300, alpha=0.8 * a, blur=5)
    return {}


def s_alone(cr, t, tl, t0, t1):
    c = cues(tl, "e5")
    palace_glow(cr, t)
    priests = prog(t, c["D"] - 0.3, 0.5)
    fire(cr, t, 560, G, 0.9 + 0.5 * prog(t, c["S"] - 0.2, 0.6))
    if priests > 0.01:
        sage(cr, t, "khag", 820, 0.62, mood="calm", flip=True, feet=G, alpha=priests, front=(-1.2, -0.6))
        sage(cr, t, "shukra", 960, 0.58, mood="calm", flip=True, feet=G, alpha=priests, front=(-1.1, -0.7))
    nimi(cr, t, 260, 0.8, head=0.12 if t < c["D"] else 0.0, front=(-0.5, -1.9) if t < c["D"] else (-1.4, -0.4),
         hits=[(c["D"], 0.4)])
    return {}


def s_curse(cr, t, tl, t0, t1):
    c = cues(tl, "e6")
    palace_glow(cr, t, 0.7)
    fire(cr, t, 560, G, 1.2)
    angry = t > c["A"] - 0.3
    guru(cr, t, 860, 0.78, mood="angry" if angry else "calm", flip=True,
         front=(-1.7, -0.2) if t > c["C"] - 0.2 else (-0.32, -0.55), hits=[(c["A"], 0.6), (c["C"], 0.8)])
    nimi(cr, t, 280, 0.78, front=(-0.6, -1.6) if t > c["C"] else (-0.32, -0.55), hits=[(c["C"], 0.5)])

    def ui(cr_):
        red_ring(cr_, 280, G - 420, 230, 470, prog(t, c["F"] - 0.2, 0.5), 10)
    return dict(ui=ui, flash=flash_at(t, c["C"], 0.45))


def s_both(cr, t, tl, t0, t1):
    c = cues(tl, "e7")
    palace_glow(cr, t, 0.6)
    fall = prog(t, c["X"] - 0.2, 0.9)
    nimi(cr, t, 280, 0.78, front=(-1.7, -0.2) if t > c["C"] - 0.2 else (-0.32, -0.55), hits=[(c["C"], 0.8)],
         alpha=1 - 0.85 * fall, blur=14 * fall, rot=-0.3 * fall)
    guru(cr, t, 820, 0.78, mood="shock" if t > c["F"] else "angry", flip=True, alpha=1 - 0.85 * fall,
         blur=14 * fall, rot=0.3 * fall)
    for x in (280, 820):
        soul(cr, t, x, G - 520 - 420 * ease(fall), 1.2, fall)

    def ui(cr_):
        red_ring(cr_, 820, G - 430, 230, 470, prog(t, c["F"] - 0.2, 0.5), 10)
    return dict(ui=ui, flash=flash_at(t, c["C"], 0.4) + flash_at(t, c["X"], 0.3))


def s_bed(cr, t, tl, t0, t1):
    c = cues(tl, "e8")
    glow(cr, 540, G - 300, 520, 0.4)
    bed(cr, t, 540, prog(t, t0, 0.4))
    nimi(cr, t, 560, 0.6, rot=-math.pi / 2, y=G - 255, rods=False, front=(-0.2, -0.1))
    soul(cr, t, 540 + 30 * math.sin(t * 1.3), G - 760 + 20 * math.sin(t * 2), 1.4, 1.0)
    if t > c["O"] - 0.2:
        lights(cr, t, 540, G - 220, 420, 10, 0.7 * prog(t, c["O"] - 0.2, 0.5), (1.0, 0.85, 0.45), 0.3)
    return dict(night=0.15)


def s_gods(cr, t, tl, t0, t1):
    c = cues(tl, "e9")
    warm(cr, 540, 700, 600, 0.5 * prog(t, t0, 0.6))
    lights(cr, t, 540, 800, 420, 14, 0.8 * prog(t, t0, 0.6))
    a = prog(t, t0 + 0.1, 0.6)
    indra(cr, t, 330, 0.66, feet=G - 260, alpha=a, blur=8 * (1 - a), front=(-1.4, -0.6) if t > c["W"] - 0.3
          else (-0.32, -0.55), hits=[(c["W"], 0.5)])
    soul(cr, t, 800, G - 700 + 20 * math.sin(t * 2), 1.5, 1.0)
    prop(cr, "rc_bed", 760, G, 0.55, alpha=0.5, blur=4)
    return dict(night=0.2)


def s_guess(cr, t, tl, t0, t1):
    c = cues(tl, "e10")
    glow(cr, 540, 1150, 500, 0.5)
    soul(cr, t, 540, 1180 + 25 * math.sin(t * 1.8), 2.2, 1.0)

    def ui(cr_):
        qmark(cr_, t, c["Q"] - 0.2, 540, 820, 240)
    return dict(ui=ui, night=0.35)


def s_awe(cr, t, tl, t0, t1):
    c = cues(tl, "e11")
    open_p = prog(t, c["A"] - 0.4, 1.6)
    glow(cr, 540, 1100, 760, 0.35 + 0.3 * open_p)
    eyes_field(cr, t, 12, open_p)
    body = 1 - prog(t, c["A"] - 0.3, 0.6)                 # "not a body": the body fades, the soul stays
    if body > 0.01:
        prop(cr, "rc_bed", 540, G - 40, 0.7, alpha=0.7 * body, blur=3)
        nimi(cr, t, 560, 0.48, rot=-math.pi / 2, y=G - 230, rods=False, alpha=0.6 * body, blur=3)
    n = 12
    for i in range(n):                                     # the light spreads from the soul into every eye
        u = clamp((t - c["A"] + 0.2 - 0.08 * i) / 1.0)
        if 0 < u < 1:
            x0, y0 = 540, 1150
            tx = [200, 880, 540, 150, 930, 360, 720, 220, 860, 540, 400, 700][i]
            ty = [620, 600, 760, 1000, 980, 1180, 1180, 1450, 1440, 1560, 880, 900][i]
            sparkle(cr, x0 + (tx - x0) * ease(u), y0 + (ty - y0) * ease(u), 30, 0.9)
    soul(cr, t, 540, 1150, 1.6 * (1 - 0.6 * open_p), 1.0 - 0.5 * open_p)
    return dict(night=0.15)


def s_purana(cr, t, tl, t0, t1):
    c = cues(tl, "e12")
    glow(cr, 540, 1100, 760, 0.6)
    beat = [c["P"] + 0.1 + 0.9 * k for k in range(4)]
    eyes_field(cr, t, 12, 1.0, blink_times=beat)
    return {}


def s_word(cr, t, tl, t0, t1):
    c = cues(tl, "e13")
    eye(cr, t, 540, 1450, 1.4, shut=blinking(t, (c["N"] + 0.1, c["N"] + 1.1)), king=0.6)

    def ui(cr_):
        hcard(cr_, t, t0 + 0.3, 540, 820, "निमेष", "पलक झपकना")
    return {"ui": ui}


def s_line(cr, t, tl, t0, t1):
    c = cues(tl, "e14")
    palace_glow(cr, t, 0.8)
    prop(cr, "cradle", 540, G - 360, 1.0, alpha=prog(t, t0, 0.4))
    warm(cr, 540, G - 220, 300, 0.6)
    if t > c["S"] - 0.2:
        lights(cr, t, 540, G - 300, 260, 10, prog(t, c["S"] - 0.2, 0.5))
    soul(cr, t, 540, 800 + 15 * math.sin(t * 1.6), 1.0, 0.7)
    return {}


def s_callback(cr, t, tl, t0, t1):
    c = cues(tl, "e15")
    glow(cr, 540, 1150, 700, 0.5)
    eye(cr, t, 540, 1150, 2.6, shut=blinking(t, (c["P"] + 0.2, c["H"] - 0.1)), king=1.0)
    if t > c["H"]:
        sparkle(cr, 556, 1120, 110 * clamp((t - c["H"]) * 3), 1.0)
    return {}


def s_end(cr, t, tl, t0, t1):
    c = cues(tl, "e16")
    cards = [(285, "शरीर", "वापस लेते?", c["B"]), (795, "आँखों", "में रहते?", c["A"])]

    def ui(cr_):
        for cx, big, small, tc in cards:
            hcard(cr_, t, tc - 0.2, cx, 760, big, small)
        tA = c["A"]
        if t > tA + 0.3:
            n = int((t - tA - 0.3) / 0.9)
            red_ring(cr_, cards[n % 2][0], 764, 240, 150, prog(t, tA + 0.3 + 0.9 * n, 0.35), 9)
    eye(cr, t, 540, 1450, 1.2, shut=blinking(t, (t0 + 1.2, t0 + 3.0)), king=1.0)
    return dict(ui=ui)


# ------------------------------------------------------------------ labels


LABELS = {
    "e1": [(0.2, "आपकी पलक में...", dict(y=330, size=104)),
           ("M", "एक मरा हुआ राजा!", dict(y=330, size=110, col=RED, under=True))],
    "e2": [(0.1, "आँखों में पहुँचा कैसे?", dict(y=330, size=96, col=RED))],
    "e3": [("N", "राजा निमि", dict(y=330, size=120, col=RED)),
           ("Y", "यज्ञ = बड़ी पूजा", dict(y=330, size=100))],
    "e4": [("V", "गुरु वशिष्ठ", dict(y=330, size=116)),
           ("I", "पहले इंद्र की पूजा!", dict(y=330, size=96)),
           ("W", "तुम रुको", dict(y=330, size=110, col=RED))],
    "e5": [("J", "ज़िंदगी का क्या भरोसा?", dict(y=330, size=92)),
           ("D", "दूसरे पंडितों से पूजा", dict(y=330, size=90, col=RED))],
    "e6": [("A", "गुरु आग बबूला!", dict(y=330, size=104)),
           ("C", "श्राप = बद्दुआ", dict(y=330, size=110, col=RED)),
           ("F", "तुम्हारा शरीर गिर जाए!", dict(y=330, size=84, col=RED, under=True))],
    "e7": [("C", "आपका शरीर भी!", dict(y=330, size=110, col=RED)),
           ("X", "दोनों के शरीर छूटे", dict(y=330, size=100, under=True))],
    "e8": [("O", "खुशबूदार तेलों में", dict(y=330, size=100))],
    "e9": [("D", "देवता आए", dict(y=330, size=110)),
           ("W", "शरीर वापस?", dict(y=330, size=116, col=RED))],
    "e10": [(0.05, "सोचिए...", dict(y=330, size=110)),
            ("Q", "निमि ने क्या माँगा?", dict(y=330, size=104, col=RED, under=True))],
    "e11": [("N", "शरीर नहीं!", dict(y=330, size=120, col=RED)),
            ("A", "हर जीव की आँखों में", dict(y=330, size=96, under=True))],
    "e12": [("V", "विष्णु पुराण", dict(y=330, size=116)),
            ("P", "तभी से पलकें झपकती हैं", dict(y=330, size=84, col=RED, under=True))],
    "e14": [("V", "निमि का वंश", dict(y=330, size=110)),
            ("S", "आगे सीता माँ के पिता जनक", dict(y=330, size=80, col=RED))],
    "e15": [(0.05, "पलक झपकी?", dict(y=330, size=116)),
            ("H", "निमि वहीं है!", dict(y=330, size=116, col=RED, under=True))],
    "e16": [(0.05, "आप क्या चुनते?", dict(y=330, size=100))],
}


def labels(cr, t, tl, bid, t1):
    specs = LABELS.get(bid, [])
    if not specs:
        return
    c = cues(tl, bid)
    starts = [c["t0"] + w if isinstance(w, (int, float)) else c[w] - 0.1 for w, _, _ in specs]
    if bid == "e1":
        starts[0] = 0.0                                    # the claim is on screen in frame 0
    for i, (_, text, kw) in enumerate(specs):
        kw = dict(kw)
        t_out = starts[i + 1] - 0.15 if i + 1 < len(starts) else t1 - 0.12
        label(cr, t, starts[i], text, t_out=t_out, **kw)


# ------------------------------------------------------------------ the cut list and the frame


PALACE = (1.0, 0.86, 0.60)
CURSE = (1.0, 0.62, 0.52)
HEAVEN = (0.70, 0.80, 1.0)
GOLDC = (1.0, 0.86, 0.58)

SHOTS = [
    ("e1", s_hook, dict(z=(1.0, 1.04), focus=(540, 1150), place=(GOLDC, 0.25))),
    ("e2", s_how, dict(z=(1.0, 1.04), focus=(540, 1150), place=(HEAVEN, 0.25))),
    ("e3", s_fire, dict(z=(1.2, 1.24), focus=(540, 1760), place=(PALACE, 0.3))),
    ("e4", s_guru, dict(z=(1.15, 1.2), focus=(540, 1700), place=(PALACE, 0.3))),
    ("e5", s_alone, dict(z=(1.15, 1.2), focus=(560, 1720), place=(PALACE, 0.3))),
    ("e6", s_curse, dict(z=(1.15, 1.2), focus=(560, 1700), place=(CURSE, 0.35))),
    ("e7", s_both, dict(z=(1.1, 1.14), focus=(540, 1600), place=(CURSE, 0.35))),
    ("e8", s_bed, dict(z=(1.0, 1.03), focus=(540, 1300), place=(GOLDC, 0.3))),
    ("e9", s_gods, dict(z=(1.05, 1.1), focus=(540, 1400), place=(HEAVEN, 0.3))),
    ("e10", s_guess, dict(z=(1.0, 1.05), focus=(540, 1150), place=(HEAVEN, 0.35),
                          frames=[(1.0, (540, 1150)), (1.12, (540, 1180))])),
    ("e11", s_awe, dict(z=(1.0, 1.03), focus=(540, 1100), place=(GOLDC, 0.25),
                        frames=[(1.12, (540, 1150)), (1.0, (540, 1100))])),     # a slow pull back: the awe beat
    ("e12", s_purana, dict(z=(1.0, 1.03), focus=(540, 1100), place=(GOLDC, 0.25))),
    ("e13", s_word, dict(z=(1.0, 1.04), focus=(540, 1150), place=(PALACE, 0.25),
                         frames=[(1.0, (540, 1150)), (1.08, (540, 1250))])),
    ("e14", s_line, dict(z=(1.15, 1.2), focus=(540, 1650), place=(PALACE, 0.3))),
    ("e15", s_callback, dict(z=(1.0, 1.04), focus=(540, 1150), place=(GOLDC, 0.25))),
    ("e16", s_end, dict(z=(1.0, 1.03), focus=(540, 1000), frames=[(1.0, (540, 1000))])),   # cards: stay wide
]


def shot_at(t, tl):
    cache = getattr(tl, "_nm_shots", None)
    if cache is None:
        starts = [0.0]
        for bid, _, _ in SHOTS[1:]:
            starts.append(max(T(tl, FIRST[bid]) - 0.12, starts[-1] + 0.5))
        cache = tl._nm_shots = starts
    k = 0
    for i, s in enumerate(cache):
        if t >= s:
            k = i
    return k, cache[k], cache[k + 1] if k + 1 < len(cache) else tl.total


def draw(cr, t, tl):
    k, t0, t1 = shot_at(t, tl)
    bid, fn, opt = SHOTS[k]
    z, (fx, fy) = camera_beats.camera(tl, t, t0, t1, opt)     # a new framing every line, no hold > 2.6 s
    cr.save()
    cr.translate(fx, fy)
    cr.scale(z, z)
    cr.translate(-fx, -fy)
    pc.screen(cr)
    out = fn(cr, t, tl, t0, t1) or {}
    if opt.get("place"):
        col, a = opt["place"]
        tint(cr, col, a)
    if out.get("ui"):
        out["ui"](cr)
    cr.restore()
    motes(cr, t)
    pc.lamp(cr, t, night=max(out.get("night", 0.0), opt.get("night", 0.0)), flash=out.get("flash", 0.0))
    labels(cr, t, tl, bid, t1)
    if k > 0 and t - t0 < 0.22:
        cr.set_source_rgba(0.02, 0.01, 0.0, 0.35 * (1 - (t - t0) / 0.22))
        cr.paint()
    pc.finish(cr, t)


def sfx(tl):
    """Sparse sounds, at least SFX_MIN_GAP apart: shimmer on the king in the eye, a hit on the curse, a conch as the
    gods arrive, a damaru on the guess, shimmer as the light fills every eye, a bell on the closing question."""
    c = {b: cues(tl, b) for b in CUES}
    t_end = min(c["e16"]["A"], tl["n22"].end - 0.05)
    want = [(c["e1"]["R"], "shimmer", 0), (c["e6"]["C"], "hit", 0), (t_end, "bell", 0),
            (c["e11"]["A"], "shimmer", 0), (c["e9"]["D"], "conch", 0), (c["e10"]["Q"], "damaru", 0)]
    kept = []
    for e in want:
        if e[1] in SFX_KEEP and all(abs(e[0] - k[0]) >= SFX_MIN_GAP for k in kept):
            kept.append(e)
    kept = [(after_voice(tl, a), n, d) for a, n, d in kept]
    return [(round(max(0.0, a), 3), n, d) for a, n, d in sorted(kept)]


def after_voice(tl, a):
    for b in tl.beats:
        if b.start - 0.15 <= a < b.end:
            return b.end + 0.06 if b.end + 1.0 < tl.total else max(0.0, b.start - 0.3)
    return a
