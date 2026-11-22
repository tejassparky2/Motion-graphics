"""Scenes for videos/panchagni.py: where the soul goes after death, as King Pravahana teaches it in the Chandogya
Upanishad (5.3-5.10), in Togalu Gombeyaata shadow puppets drawn in code. Frame 0 is the claim itself: a soul-light
falling from a cloud inside the rain onto a sprouting field. Short Hindi labels, a colour per place (night sky blue,
palace gold, forest green), a callback to the rain at the end.

Respect: the boy, his father and the king are all dignified; the souls are soft golden lights (scenes_mrityu.soul),
never bodies or ghosts; no claim that science proves any of it.

Shot list (line: what is on the screen)
  p1   HOOK: night sky, a cloud, rain; one soul-light falls inside the rain and lands; a sprout grows where it lands
  p2   the king with a glowing secret in his hand; a boy looks up at him
  p3   Shvetaketu with piles of palm-leaf books; his father teaching beside him
  p4   the palace: the boy walks in to the king; "yes, everything!"
  p5   the king asks; three question cards drop in beside the boy
  p6   the boy hangs his head; red question marks round him
  p7   home: the boy complains to his father; the father is shocked, then walks off to learn
  p8   the palace: the father bows to the king; the king's glowing secret
  p9   two paths rise from the earth: gold light to the sun, grey smoke to the moon
  p10  a sage meditating in the forest; his soul rises up the golden path into the sun; "never returns"
  p11  a king gives alms; that soul rises through the smoke to the moon; its merit bar drains; it slips off
  p12  the moon and the soul, a red "?"
  p13  the soul comes down: wind swirls, smoke, a cloud, then rain
  p14  a field greens in the rain; a man eats; a cradle lights up: a new baby
  p15  the cycle: moon, cloud, rain, grain, cradle, round and round, souls travelling it
  p16  CALLBACK: a town at night in the rain; one drop glows gold
  p17  two cards (रोशनी? / वापसी?) under a sun and a moon, a red ring alternating
"""
import math

import dharmavyadha_cast as DV
import camera_beats
import puppet_core as pc
from channel import SFX_KEEP, SFX_MIN_GAP
from poster import clamp, ease, prog
from puppet_core import hop_walk, keyed, prop
from scenes_ashtavakra2 import hcard, label
from scenes_bhrigu import sage
from scenes_dharmavyadha import kau_sit
from scenes_hanuman_curse import qmark
from scenes_jarasandha import INK, RED, glow, motes, red_ring, walk_legs
from scenes_jayadratha import flash_at, tint
from scenes_kaikeyi import fig, kekaya
from scenes_lakshman_rekha import sparkle
from scenes_mandhata import held, lights, warm
from scenes_manthara import dots_path, ground, puffs
from scenes_mrityu import soul
from scenes_nahusha import G, arrow, woods
from scenes_six_a import kacha
from scenes_six_c import rain
from shots import T

MISSES = set()
PARCH = pc.PARCH
SUN_XY = (250, 640)
MOON_XY = (830, 640)

FIRST = {"p1": "p01", "p2": "p02", "p3": "p03", "p4": "p05", "p5": "p08", "p6": "p12", "p7": "p13", "p8": "p16",
         "p9": "p17", "p10": "p18", "p11": "p21", "p12": "p24", "p13": "p25", "p14": "p27", "p15": "p29",
         "p16": "p30", "p17": "p31"}

CUES = {
    "p1": (("U", "p01", "उपनिषद", 0.1, (("t0", 0.2),)), ("M", "p01", "मरने", 0.3, (("U", 0.4),)),
           ("B", "p01", "बारिश", 0.65, (("M", 0.6),)), ("L", "p01", "लौटती", 0.9, (("B", 0.6),))),
    "p2": (("R", "p02", "राज़", 0.2, (("t0", 0.1),)), ("K", "p02", "लड़के", 0.85, (("R", 0.6),))),
    "p3": (("S", "p03", "श्वेतकेतु", 0.7, (("t0", 0.3),)), ("P", "p04", "पिता", 0.15, (("S", 0.5),)),
           ("A", "p04", "सब", 0.75, (("P", 0.5),))),
    "p4": (("M", "p05", "महल", 0.7, (("t0", 0.8),)), ("Q", "p06", "सिखाया", 0.8, (("M", 0.6),)),
           ("H", "p07", "हाँ", 0.4, (("Q", 0.5),)), ("S", "p07", "सब", 0.75, (("H", 0.3),))),
    "p5": (("F", "p08", "पाँच", 0.5, (("t0", 0.3),)), ("Q1", "p09", "मरने", 0.2, (("F", 0.5),)),
           ("Q2", "p10", "वापस", 0.3, (("Q1", 0.8),)), ("Q3", "p11", "भर", 0.75, (("Q2", 0.8),))),
    "p6": (("E", "p12", "एक", 0.3, (("t0", 0.1),)), ("N", "p12", "नहीं", 0.85, (("E", 0.5),))),
    "p7": (("G", "p13", "घर", 0.2, (("t0", 0.1),)), ("K", "p13", "कहा", 0.6, (("G", 0.6),)),
           ("P", "p14", "पिता", 0.2, (("K", 0.6),)), ("N", "p14", "नहीं", 0.85, (("P", 0.5),)),
           ("S", "p15", "सीखने", 0.75, (("N", 0.6),))),
    "p8": (("R", "p16", "राज़", 0.45, (("t0", 0.4),)), ("K", "p16", "राजाओं", 0.8, (("R", 0.4),))),
    "p9": (("D", "p17", "दो", 0.65, (("t0", 0.6),)),),
    "p10": (("L", "p18", "रोशनी", 0.6, (("t0", 0.2),)), ("B", "p19", "भगवान", 0.45, (("L", 0.6),)),
            ("U", "p19", "ऊपर", 0.85, (("B", 0.5),)), ("N", "p20", "कभी", 0.4, (("U", 0.5),))),
    "p11": (("S", "p21", "धुएँ", 0.6, (("t0", 0.2),)), ("D", "p22", "दान", 0.35, (("S", 0.5),)),
            ("C", "p22", "चाँद", 0.85, (("D", 0.8),)), ("F", "p23", "फल", 0.45, (("C", 0.6),)),
            ("V", "p23", "वापस", 0.85, (("F", 0.6),))),
    "p12": (("K", "p24", "कैसे", 0.6, (("t0", 0.3),)),),
    "p13": (("H", "p25", "हवा", 0.25, (("t0", 0.1),)), ("D", "p25", "धुआँ", 0.6, (("H", 0.5),)),
            ("B", "p25", "बादल", 0.9, (("D", 0.5),)), ("R", "p26", "बारिश", 0.45, (("B", 0.6),)),
            ("G", "p26", "गिरते", 0.85, (("R", 0.5),))),
    "p14": (("A", "p27", "अनाज", 0.25, (("t0", 0.2),)), ("K", "p27", "खाता", 0.85, (("A", 0.8),)),
            ("N", "p28", "नया", 0.55, (("K", 0.6),)), ("J", "p28", "जन्म", 0.85, (("N", 0.3),))),
    "p15": (("D", "p29", "दुनिया", 0.25, (("t0", 0.2),)), ("L", "p29", "लौटती", 0.85, (("D", 0.8),))),
    "p16": (("A", "p30", "आज", 0.1, (("t0", 0.0),)), ("B", "p30", "बारिश", 0.35, (("A", 0.3),)),
            ("J", "p30", "जन्म", 0.85, (("B", 0.6),))),
    "p17": (("R", "p31", "रोशनी", 0.3, (("t0", 0.6),)), ("V", "p31", "वापस", 0.65, (("R", 0.4),))),
}


def cue(tl, line, word, frac):
    try:
        return T(tl, line, {"hi": word})
    except (KeyError, ValueError):
        MISSES.add((line, word))
        return T(tl, line, frac)


def cues(tl, shot):
    cache = getattr(tl, "_pg_cues", None)
    if cache is None:
        cache = tl._pg_cues = {}
    if shot not in cache:
        out = {"t0": T(tl, FIRST[shot])}
        for name, line, word, frac, cons in CUES[shot]:
            v = cue(tl, line, word, frac)
            for after, gap in cons:
                v = max(v, out[after] + gap)
            out[name] = v
        cache[shot] = out
    return cache[shot]


# ------------------------------------------------------------------ people and sets


def boy(cr, t, x, s=0.62, mood="calm", **kw):
    """Shvetaketu: six_cast_a's young student (top-knot, white dhoti, sacred thread)."""
    return kacha(cr, t, x, s, mood=mood, feet=kw.pop("feet", G), **kw)


def father(cr, t, x, s=0.68, mood="calm", **kw):
    kw.setdefault("feet", G)
    return sage(cr, t, "rishi", x, s, mood=mood, **kw)


def king(cr, t, x, s=0.74, **kw):
    kw.setdefault("feet", G)
    return kekaya(cr, t, x, s, **kw)


def night(cr, t, a=1.0):
    glow(cr, 540, 900, 760, 0.45 * a)
    for i in range(26):                                    # stars
        x = (i * 397) % 1080
        y = 180 + (i * 233) % 900
        sparkle(cr, x, y, 10 + 6 * math.sin(t * 2 + i), 0.6 * a, col=(0.95, 0.95, 1.0))


def palace(cr, t):
    prop(cr, "lr_palace", 540, G + 10, 0.92, alpha=0.9, blur=1)
    glow(cr, 540, G - 500, 520, 0.5)


def secret(cr, t, x, y, a=1.0):
    """The king's secret: a soul-light in his palm."""
    soul(cr, t, x, y, 0.9, a)


def field(cr, t, green=1.0, y=G):
    prop(cr, "c6_ground", 540, y + 20, 0.6)
    for i, x in enumerate((90, 250, 410, 830, 990)):
        if green < 0.99:
            prop(cr, "c6_crop_dry", x, y, 0.9 + 0.08 * (i % 2), alpha=1 - green)
        if green > 0.01:
            k = 0.6 + 0.4 * ease(green)
            prop(cr, "c6_crop_green", x, y, k + 0.05 * (i % 2), alpha=green, rot=0.02 * math.sin(t * 1.5 + i))


def swirl(cr, x, y, r, p, a=1.0):
    """A wind curl drawn up to p."""
    if p <= 0.01 or a <= 0.01:
        return
    cr.save()
    cr.set_source_rgba(0.30, 0.42, 0.62, 0.85 * a)
    cr.set_line_width(16)
    cr.set_line_cap(1)
    n = int(40 * p) + 2
    for i in range(n):
        u = i / 40
        ang = 4.2 * u * math.pi
        rr = r * (1 - 0.7 * u)
        px, py = x - r * 2.2 * (1 - u) + rr * math.cos(ang), y + rr * math.sin(ang)
        (cr.move_to if i == 0 else cr.line_to)(px, py)
    cr.stroke()
    cr.restore()


def merit_bar(cr, x, y, lvl, a):
    if a <= 0.01:
        return
    w_, h_ = 280, 42
    cr.save()
    cr.set_source_rgba(*PARCH, 0.95 * a)
    cr.rectangle(x - 8, y - 8, w_ + 16, h_ + 16)
    cr.fill()
    cr.set_source_rgba(0.95, 0.70, 0.15, a)
    cr.rectangle(x, y, w_ * lvl, h_)
    cr.fill()
    cr.set_source_rgba(*INK, a)
    cr.set_line_width(5)
    cr.rectangle(x - 8, y - 8, w_ + 16, h_ + 16)
    cr.stroke()
    cr.restore()


def path_pts(p0, p1, bend, n=40):
    (x0, y0), (x1, y1) = p0, p1
    c = ((x0 + x1) / 2 + bend, (y0 + y1) / 2)
    return [((1 - u) ** 2 * x0 + 2 * (1 - u) * u * c[0] + u * u * x1,
             (1 - u) ** 2 * y0 + 2 * (1 - u) * u * c[1] + u * u * y1) for u in (k / n for k in range(n + 1))]


def along(pts, u):
    u = clamp(u)
    f = u * (len(pts) - 1)
    i = min(int(f), len(pts) - 2)
    k = f - i
    return pts[i][0] + (pts[i + 1][0] - pts[i][0]) * k, pts[i][1] + (pts[i + 1][1] - pts[i][1]) * k


LIGHT_PATH = path_pts((540, G - 300), SUN_XY, -160)
SMOKE_PATH = path_pts((540, G - 300), MOON_XY, 160)


def light_road(cr, t, p, a=1.0):
    if p <= 0.01:
        return
    dots_path(cr, LIGHT_PATH, p, col=(1.0, 0.82, 0.30), a=a, r=15, every=2)
    for i in range(6):
        u = ((t * 0.25 + i / 6) % 1.0) * p
        x, y = along(LIGHT_PATH, u)
        sparkle(cr, x, y, 22, 0.8 * a)


def smoke_road(cr, t, p, a=1.0):
    if p <= 0.01:
        return
    n = int(14 * p)
    for i in range(n):
        x, y = along(SMOKE_PATH, i / 13)
        puffs(cr, x + 12 * math.sin(t + i), y, 0.5, 0.6 * a)


def sun_moon(cr, t, a=1.0):
    warm(cr, *SUN_XY, 260, 0.6 * a)
    prop(cr, "sun", *SUN_XY, 0.62, rot=0.1 * t, alpha=a)
    glow(cr, *MOON_XY, 240, 0.5 * a)
    prop(cr, "moon", *MOON_XY, 0.6, alpha=a)


# ------------------------------------------------------------------ the shots


def s_hook(cr, t, tl, t0, t1):
    c = cues(tl, "p1")
    night(cr, t)
    field(cr, t, green=prog(t, c["L"] - 0.1, 0.8))
    for x, y, s_ in ((280, 700, 2.0), (760, 640, 2.2)):
        prop(cr, "rr_lcloud", x + 20 * math.sin(t * 0.4 + x), y, s_, alpha=0.95)
    rain(cr, t, 0.6 + 0.4 * prog(t, c["B"] - 0.3, 0.4), y0=760, y1=G)
    u = clamp((t - 0.1) / max(1.0, c["L"] - 0.1))
    y = 820 + (G - 160 - 820) * ease(u)
    soul(cr, t, 540 + 30 * math.sin(t * 2), y, 1.8, 1.0)
    if t > c["L"]:
        k = t - c["L"]
        sparkle(cr, 540, G - 120, 160 * clamp(k * 3) * clamp(2 - k), 1.0)
    return dict(flash=flash_at(t, c["L"], 0.3), night=0.35)


def s_secret(cr, t, tl, t0, t1):
    c = cues(tl, "p2")
    palace(cr, t)
    pts = king(cr, t, 380, 0.8, front=(-1.4, -0.6))
    hx, hy = pc_user(cr, pts["handF"])
    secret(cr, t, hx + 30, hy - 70, prog(t, c["R"] - 0.2, 0.4))
    boy(cr, t, 800, 0.56, mood="shock" if t > c["K"] else "calm", flip=True, head=-0.15)
    return {}


def pc_user(cr, p):
    return cr.device_to_user(*p)


def s_student(cr, t, tl, t0, t1):
    c = cues(tl, "p3")
    ground(cr, G, a=0.7)
    prop(cr, "lr_hut", 860, G + 8, 0.7, alpha=0.6, blur=2)
    n = int(1 + 6 * prog(t, c["A"] - 0.3, 1.0))
    for k in range(n):                                     # the pile of palm-leaf books grows
        prop(cr, "lr_board", 300, G - 30 - 34 * k, 0.28, rot=0.03 * ((k % 3) - 1))
    boy(cr, t, 440, 0.66, mood="smile" if t > c["A"] - 0.2 else "calm", front=(-1.2, -0.8), ph=0.2)
    father(cr, t, 760, 0.7, mood="smile", flip=True, front=(-1.5, -0.4), hits=[(c["P"], 0.4)],
           alpha=prog(t, c["P"] - 0.3, 0.4))
    return {}


def s_palace(cr, t, tl, t0, t1):
    c = cues(tl, "p4")
    palace(cr, t)
    king(cr, t, 330, 0.8, front=(-1.3, -0.5) if t > c["Q"] - 0.3 else (-0.32, -0.55), hits=[(c["Q"], 0.4)])
    x, bob, rock, ph = hop_walk(t, t0, t0 + 2.4, 1150, 760, 0.42)
    proud = t > c["H"] - 0.2
    boy(cr, t, x, 0.62, mood="smile" if proud else "calm", flip=True, legs=walk_legs(ph), rot=rock,
        y=G - 434 * 0.62 + bob, front=(-2.5, -0.6) if proud else (-0.32, -0.55), hits=[(c["H"], 0.5)])
    return {}


QS = (("Q1", "मरने के बाद कहाँ?"), ("Q2", "वापस कैसे?"), ("Q3", "वो दुनिया भरती क्यों नहीं?"))


def s_questions(cr, t, tl, t0, t1):
    c = cues(tl, "p5")
    palace(cr, t)
    king(cr, t, 270, 0.8, front=(-1.6, -0.2), hits=[(c["Q1"], 0.4), (c["Q2"], 0.4), (c["Q3"], 0.4)])
    worried = t > c["Q2"]
    boy(cr, t, 820, 0.62, mood="shock" if worried else "calm", flip=True, head=0.1 * worried, ph=0.4)

    def ui(cr_):
        for k, (key, text) in enumerate(QS):
            label(cr_, t, c[key] - 0.1, f"{k + 1}. {text}", x=540, y=760 + 130 * k, size=64,
                  col=RED if k == 2 else INK, t_out=t1 - 0.1)
    return dict(ui=ui)


def s_blank(cr, t, tl, t0, t1):
    c = cues(tl, "p6")
    glow(cr, 540, G - 500, 520, 0.4)
    ground(cr, G, a=0.6)
    boy(cr, t, 540, 0.8, mood="shut", head=0.35, front=(-0.1, -0.2), backa=(0.1, -0.1))

    def ui(cr_):
        for k, (x, y, sz) in enumerate(((260, 900, 170), (820, 860, 200), (300, 1260, 150))):
            qmark(cr_, t, c["E"] + 0.25 * k, x, y, sz)
    return dict(ui=ui, night=0.25)


def s_home(cr, t, tl, t0, t1):
    c = cues(tl, "p7")
    ground(cr, G, a=0.7)
    prop(cr, "lr_hut", 820, G + 8, 0.75, alpha=0.7, blur=1)
    boy(cr, t, 360, 0.62, mood="angry" if t < c["P"] else "shut", front=(-1.5, -0.3) if t < c["P"] else
        (-0.32, -0.55), hits=[(c["K"], 0.5)], ph=0.3)
    if t < c["S"] - 0.2:
        father(cr, t, 700, 0.7, mood="shock" if t > c["P"] - 0.2 else "calm", flip=True, head=0.1, ph=0.8)
    else:
        x, bob, rock, ph = hop_walk(t, c["S"] - 0.2, c["S"] + 2.0, 700, 1180, 0.42)
        father(cr, t, x, 0.7, mood="calm", legs=walk_legs(ph), rot=rock, y=G - 434 * 0.7 + bob, ph=0.8)
    return {}


def s_teach(cr, t, tl, t0, t1):
    c = cues(tl, "p8")
    palace(cr, t)
    pts = king(cr, t, 330, 0.8, front=(-1.4, -0.6))
    hx, hy = pc_user(cr, pts["handF"])
    secret(cr, t, hx + 30, hy - 70, 1.0)
    father(cr, t, 760, 0.66, flip=True, front=(-0.75, -1.85), backa=(-0.8, -1.8), head=0.3, ph=0.4)
    g = prog(t, c["K"] - 0.2, 0.4)
    if g > 0.01:
        lights(cr, t, hx + 30, hy - 80, 180, 12, g)
    return {}


def s_paths(cr, t, tl, t0, t1):
    c = cues(tl, "p9")
    night(cr, t)
    field(cr, t, green=0.6)
    sun_moon(cr, t, prog(t, t0, 0.4))
    p = prog(t, c["D"] - 0.4, 1.2)
    light_road(cr, t, p)
    smoke_road(cr, t, p)
    soul(cr, t, 540, G - 300 + 8 * math.sin(t * 2), 1.0, 1.0)
    return dict(night=0.2)


def s_light(cr, t, tl, t0, t1):
    c = cues(tl, "p10")
    night(cr, t)
    woods(cr, t, trees=((80, 0.62, 6, 0.7, True), (1020, 0.7, 4, 0.8, False)))
    sun_moon(cr, t, 1.0)
    light_road(cr, t, 1.0)
    kau_sit(cr, t, 540, G, 0.75, mood="calm")
    glow(cr, 540, G - 300, 300, 0.4 + 0.4 * prog(t, c["B"] - 0.2, 0.5))
    u = ease(clamp((t - c["U"] + 0.4) / 2.2))
    if t > c["U"] - 0.4:
        x, y = along(LIGHT_PATH, u)
        soul(cr, t, x, y, 0.9, 1.0 - 0.6 * prog(t, c["U"] + 2.0, 0.5))
    if u > 0.95:
        warm(cr, *SUN_XY, 360, 0.6 + 0.2 * math.sin(t * 5))

    def ui(cr_):
        label(cr_, t, c["N"] - 0.1, "वापसी नहीं", x=SUN_XY[0] + 40, y=SUN_XY[1] + 230, size=70, col=RED,
              t_out=t1 - 0.1)
    return dict(ui=ui, night=0.15)


def s_smoke(cr, t, tl, t0, t1):
    c = cues(tl, "p11")
    night(cr, t)
    ground(cr, G, a=0.7)
    sun_moon(cr, t, 1.0)
    smoke_road(cr, t, 1.0)
    give = t > c["D"] - 0.3
    king(cr, t, 330, 0.66, front=(-1.4, -0.4) if give else (-0.32, -0.55), hits=[(c["D"], 0.4)],
         extra={"kekaya_armF_lo": held("dv_bowl", (-1.4, -0.4), 0.6, dy=168)} if give else None)
    fig(cr, DV.HUS, "dv_hus", t, 700, 0.6, feet=G, flip=True, front=(-1.3, -0.3) if give else (-0.75, -1.85),
        backa=(-0.8, -1.8), head=0.15, ph=0.7)
    u = ease(clamp((t - c["D"] - 0.3) / max(1.0, c["C"] - c["D"])))
    drop = ease(clamp((t - c["V"] + 0.1) / 0.8))
    if t > c["D"]:
        x, y = along(SMOKE_PATH, u)
        soul(cr, t, x, y + 380 * drop, 0.8, 1.0)

    def ui(cr_):
        a = prog(t, c["F"] - 0.3, 0.3)
        lvl = 1 - ease(clamp((t - c["F"]) / max(0.6, c["V"] - c["F"])))
        merit_bar(cr_, MOON_XY[0] - 140, MOON_XY[1] + 190, lvl, a)
        label(cr_, t, c["F"] - 0.1, "पुण्य", x=MOON_XY[0], y=MOON_XY[1] + 300, size=60, t_out=t1 - 0.1)
    return dict(ui=ui, night=0.2)


def s_how(cr, t, tl, t0, t1):
    c = cues(tl, "p12")
    night(cr, t)
    glow(cr, 540, 900, 520, 0.7)
    prop(cr, "moon", 540, 900, 1.6, rot=0.05 * math.sin(t))
    soul(cr, t, 540 + 120 * math.sin(t * 1.4), 1250 + 30 * math.sin(t * 2.3), 1.2, 1.0)

    def ui(cr_):
        qmark(cr_, t, c["K"] - 0.15, 860, 1250, 260)
    return dict(ui=ui, night=0.3)


def s_return(cr, t, tl, t0, t1):
    c = cues(tl, "p13")
    night(cr, t)
    field(cr, t, green=0.2)
    tH, tD, tB, tR, tG = c["H"], c["D"], c["B"], c["R"], c["G"]
    swirl(cr, 760, 760, 180, prog(t, tH - 0.1, 0.6), 1 - 0.6 * prog(t, tB, 0.5))
    glow(cr, 700, 800, 300, 0.5 * prog(t, tH - 0.1, 0.4))
    if t > tD - 0.2:
        for i in range(4):
            puffs(cr, 440 + 90 * i, 920 - 40 * i + 10 * math.sin(t + i), 0.95, 0.85 * prog(t, tD - 0.2, 0.4))
    cl = prog(t, tB - 0.2, 0.5)
    prop(cr, "rr_lcloud", 540, 640, 1.6 * (0.6 + 0.4 * cl), alpha=cl)
    rain(cr, t, prog(t, tR - 0.2, 0.4), y0=720, y1=G)
    keys = [(t0, (900, 520)), (tH, (760, 760)), (tD, (600, 880)), (tB, (540, 640)), (tR, (540, 900)),
            (tG, (540, G - 140))]
    x, y = keyed(t, keys, 0.5, 1.1)
    soul(cr, t, x, y, 1.3, 1.0)
    return dict(night=0.2, flash=flash_at(t, tG + 0.4, 0.2))


def s_birth(cr, t, tl, t0, t1):
    c = cues(tl, "p14")
    tA, tK, tN, tJ = c["A"], c["K"], c["N"], c["J"]
    ground(cr, G, a=0.6)
    if t < tN - 0.2:
        rain(cr, t, 0.5 * (1 - prog(t, tA + 1.0, 0.6)), y0=200, y1=G)
        field(cr, t, green=prog(t, tA - 0.3, 1.0))
        eat = t > tK - 0.6
        fig(cr, DV.HUS, "dv_hus", t, 640, 0.62, feet=G, flip=True,
            front=(-2.3, -1.7) if eat and math.sin((t - tK) * 6) > 0 else (-1.2, -0.6),
            ph=0.4)
        prop(cr, "c6_plate", 470, G - 330, 0.45)
        soul(cr, t, 470 + 20 * math.sin(t * 2), G - 420, 0.8, 1.0)
    else:
        g = prog(t, tN - 0.2, 0.5)
        glow(cr, 540, G - 500, 460, 0.7 * g)
        warm(cr, 540, G - 520, 360, 0.6 * prog(t, tJ - 0.2, 0.4))
        prop(cr, "cradle", 540, G - 760, 1.0, rot=0.05 * math.sin(t * 2.2), alpha=g)
        prop(cr, "av_swaddle", 540, G - 470, 0.9, alpha=g)
        lights(cr, t, 540, G - 520, 260, 14, prog(t, tJ - 0.2, 0.4))
    return dict(flash=flash_at(t, tN - 0.2, 0.25))


CYCLE = [(540, 640), (860, 900), (860, 1300), (540, 1520), (220, 1300), (220, 900)]
CYCLE_ICON = (("moon", 0.75), ("rr_lcloud", 1.1), ("c6_crop_green", 0.75), ("c6_plate", 0.75), ("cradle", 0.5),
              ("sun", 0.0))


def s_cycle(cr, t, tl, t0, t1):
    c = cues(tl, "p15")
    night(cr, t)
    ring = [(540 + 330 * math.sin(a), 1080 - 430 * math.cos(a)) for a in (k / 60 * 2 * math.pi for k in range(61))]
    dots_path(cr, ring, prog(t, t0, 1.2), col=(1.0, 0.86, 0.45), a=0.9, r=8, every=2)
    for k, ((x, y), (name, s_)) in enumerate(zip(CYCLE, CYCLE_ICON)):
        if s_ > 0:
            a = prog(t, t0 + 0.25 * k, 0.3)
            dy = -170 if name == "cradle" else (60 if name in ("c6_crop_green", "c6_plate") else 0)
            prop(cr, name, x, y + dy, s_, alpha=a)
    for i in range(3):                                      # souls travelling round and round
        u = (t * 0.18 + i / 3) % 1.0
        a = 2 * math.pi * u
        soul(cr, t, 540 + 330 * math.sin(a), 1080 - 430 * math.cos(a), 0.55, prog(t, c["L"] - 0.6, 0.5))
    return dict(night=0.2)


def s_today(cr, t, tl, t0, t1):
    c = cues(tl, "p16")
    night(cr, t)
    prop(cr, "mt_city", 540, G - 40, 0.85, alpha=0.85, blur=1)
    ground(cr, G, a=0.6)
    rain(cr, t, 0.9, y0=0, y1=G)
    u = clamp((t - c["B"] + 0.2) / max(1.0, c["J"] - c["B"] + 0.4))
    y = 300 + (G - 200 - 300) * ease(u)
    soul(cr, t, 560, y, 1.1, prog(t, c["B"] - 0.3, 0.3))
    if t > c["J"]:
        k = t - c["J"]
        sparkle(cr, 560, G - 200, 200 * clamp(k * 3) * clamp(2.2 - k), 1.0)
    return dict(night=0.3, flash=flash_at(t, c["J"], 0.25))


def s_end(cr, t, tl, t0, t1):
    c = cues(tl, "p17")
    tR, tV = c["R"], c["V"]
    night(cr, t)
    warm(cr, 280, 1200, 260, 0.6)
    prop(cr, "sun", 280, 1200, 0.85, rot=0.1 * t)
    glow(cr, 800, 1200, 240, 0.5)
    prop(cr, "moon", 800, 1200, 0.8)
    cards = ((280, "रोशनी?", "कभी वापस नहीं", tR - 0.1), (800, "वापसी?", "बारिश बनकर", tV - 0.1))

    def ui(cr_):
        for cx, big, small, tc in cards:
            hcard(cr_, t, tc - 0.2, cx, 640, big, small)
        if t > tV + 0.3:
            n = int((t - tV - 0.3) / 0.9)
            k = n % 2
            red_ring(cr_, cards[k][0], 644, 240, 150, prog(t, tV + 0.3 + 0.9 * n, 0.35), 9)
    return dict(ui=ui, night=0.2)


# ------------------------------------------------------------------ labels


LABELS = {
    "p1": [(0.25, "मरने के बाद...", dict(y=330, size=96)),
           ("B", "आत्मा = बारिश?", dict(y=330, size=110, col=RED, under=True))],
    "p2": [("R", "एक राजा का राज़", dict(y=330, size=96))],
    "p3": [("S", "श्वेतकेतु", dict(y=330, size=120, col=RED)),
           ("P", "पिता उद्दालक ने सब पढ़ाया", dict(y=330, size=72))],
    "p4": [("M", "राजा प्रवाहण", dict(y=330, size=110)),
           ("Q", "सब सीख लिया?", dict(y=330, size=96)),
           ("H", "हाँ, सब कुछ!", dict(y=330, size=110, col=RED, under=True))],
    "p5": [("F", "पाँच सवाल", dict(y=330, size=120, col=RED))],
    "p6": [("E", "एक भी जवाब नहीं!", dict(y=330, size=100, col=RED, under=True))],
    "p7": [("K", "आपने तो कहा था, सब सिखा दिया!", dict(y=330, size=64)),
           ("N", "पिता को भी नहीं पता!", dict(y=330, size=90, col=RED)),
           ("S", "पिता चले सीखने", dict(y=330, size=96))],
    "p8": [("R", "ये राज़ आज तक...", dict(y=330, size=90)),
           ("K", "सिर्फ़ राजाओं को पता था", dict(y=330, size=80, col=RED, under=True))],
    "p9": [("D", "मरने के बाद: दो रास्ते", dict(y=330, size=88, col=RED))],
    "p10": [("L", "1. रोशनी का रास्ता", dict(y=330, size=96)),
            ("B", "सच्चे मन से भगवान की खोज", dict(y=330, size=70)),
            ("N", "कभी वापस नहीं!", dict(y=330, size=104, col=RED, under=True))],
    "p11": [("S", "2. धुएँ का रास्ता", dict(y=330, size=96)),
            ("D", "अच्छे काम और दान", dict(y=330, size=90)),
            ("C", "चाँद तक!", dict(y=330, size=110, col=RED)),
            ("F", "फल खत्म... वापसी", dict(y=330, size=88, under=True))],
    "p12": [("K", "पर वापस कैसे?", dict(y=330, size=110, col=RED))],
    "p13": [("H", "हवा", dict(y=330, size=120)),
            ("D", "धुआँ", dict(y=330, size=120)),
            ("B", "बादल", dict(y=330, size=120)),
            ("R", "बारिश!", dict(y=330, size=130, col=RED, under=True))],
    "p14": [("A", "बारिश से अनाज", dict(y=330, size=100)),
            ("K", "अनाज से इंसान", dict(y=330, size=100)),
            ("N", "एक नया जन्म!", dict(y=330, size=110, col=RED, under=True))],
    "p15": [("D", "वो दुनिया कभी नहीं भरती", dict(y=330, size=80)),
            ("L", "आत्माएँ लौटती रहती हैं", dict(y=330, size=84, col=RED, under=True))],
    "p16": [("A", "आज की बारिश...", dict(y=330, size=100)),
            ("J", "किसी का अगला जन्म?", dict(y=330, size=96, col=RED, under=True))],
    "p17": [(0.05, "आप कौन सा रास्ता चुनोगे?", dict(y=300, size=80))],
}


def labels(cr, t, tl, bid, t1):
    specs = LABELS.get(bid, [])
    if not specs:
        return
    c = cues(tl, bid)
    starts = [c["t0"] + w if isinstance(w, (int, float)) else c[w] - 0.1 for w, _, _ in specs]
    if bid == "p1":
        starts[0] = 0.25
    for i, (_, text, kw) in enumerate(specs):
        kw = dict(kw)
        t_out = kw.pop("out", None)
        if t_out is None:
            t_out = starts[i + 1] - 0.15 if i + 1 < len(starts) else t1 - 0.12
        label(cr, t, starts[i], text, t_out=t_out, **kw)


# ------------------------------------------------------------------ the cut list and the frame


SKY = (0.62, 0.72, 1.0)
PALACE = (1.0, 0.86, 0.60)
HOME = (1.0, 0.80, 0.58)
FOREST = (0.86, 1.0, 0.78)
GOLDC = (1.0, 0.86, 0.58)

SHOTS = [
    ("p1", s_hook, dict(z=(1.08, 1.12), focus=(540, 1300), place=(SKY, 0.35))),
    ("p2", s_secret, dict(z=(1.2, 1.24), focus=(560, 1760), place=(PALACE, 0.3))),
    ("p3", s_student, dict(z=(1.25, 1.3), focus=(560, 1760), place=(HOME, 0.3))),
    ("p4", s_palace, dict(z=(1.2, 1.24), focus=(540, 1760), place=(PALACE, 0.3))),
    ("p5", s_questions, dict(z=(1.0, 1.03), focus=(540, 1300), place=(PALACE, 0.3),
                             frames=[(1.0, (540, 1300)), (1.08, (540, 1400))])),
    ("p6", s_blank, dict(z=(1.15, 1.2), focus=(540, 1500), place=(SKY, 0.3))),
    ("p7", s_home, dict(z=(1.25, 1.3), focus=(540, 1760), place=(HOME, 0.3))),
    ("p8", s_teach, dict(z=(1.2, 1.24), focus=(540, 1760), place=(PALACE, 0.3))),
    ("p9", s_paths, dict(z=(1.0, 1.03), focus=(540, 1100), place=(SKY, 0.3))),
    ("p10", s_light, dict(z=(1.05, 1.08), focus=(540, 1500), place=(FOREST, 0.25))),
    ("p11", s_smoke, dict(z=(1.0, 1.04), focus=(540, 1200), place=(SKY, 0.3))),
    ("p12", s_how, dict(z=(1.0, 1.05), focus=(540, 1100), place=(SKY, 0.35))),
    ("p13", s_return, dict(z=(1.0, 1.03), focus=(540, 1100), place=(SKY, 0.3))),
    ("p14", s_birth, dict(z=(1.05, 1.1), focus=(540, 1500), place=(GOLDC, 0.3))),
    ("p15", s_cycle, dict(z=(1.0, 1.03), focus=(540, 1080), place=(GOLDC, 0.3),
                          frames=[(1.0, (540, 1080)), (1.08, (540, 1080))])),
    ("p16", s_today, dict(z=(1.0, 1.04), focus=(540, 1400), place=(SKY, 0.35))),
    ("p17", s_end, dict(z=(1.0, 1.03), focus=(540, 1000), frames=[(1.0, (540, 1000))])),   # cards: stay wide
]


def shot_at(t, tl):
    cache = getattr(tl, "_pg_shots", None)
    if cache is None:
        starts = [0.0]
        for bid, _, _ in SHOTS[1:]:
            starts.append(max(T(tl, FIRST[bid]) - 0.12, starts[-1] + 0.5))
        cache = tl._pg_shots = starts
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
    """Sparse sounds, at least SFX_MIN_GAP apart: shimmer as the soul lands in the hook, a bell on "five questions",
    a conch at the two paths, shimmer as the soul enters the sun, a hit as the new baby lights up, a bell on the
    closing question."""
    c = {b: cues(tl, b) for b in CUES}
    t_end = min(c["p17"]["V"], tl["p31"].end - 0.05)
    want = [(c["p1"]["L"], "shimmer", 0), (c["p9"]["D"], "conch", 0), (t_end, "bell", 0),
            (c["p14"]["J"], "shimmer", 0), (c["p5"]["F"], "bell", 0), (c["p10"]["U"], "shimmer", 0),
            (c["p12"]["K"], "damaru", 0)]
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
