"""Scenes for videos/samba_musal.py: Samba's prank, the iron club, and the arrow that struck Krishna's foot
(Bhagavata 11.1, 11.30), in Togalu Gombeyaata shadow puppets drawn in code. Frame 0 is the claim: an arrow with a
glowing iron tip, and the ghost of the iron club it came from. Every step of the chain gets its own picture, so a
child can follow it: prank -> curse -> club -> powder in the sea -> grass -> the fight; the last lump -> fish ->
hunter's arrowhead -> Krishna's foot. Short Hindi labels; a colour per place.

Respect: the sages are dignified and angry, not mocked; the fight is two silhouettes swinging and fading (no
wounds); Krishna is never shown hurt: a soft light at the tree, then calm and blessing ("this was My own wish").

Shot list
  f1  HOOK (m01): an arrow with a glowing iron tip; the club's ghost behind it
  f2  (m02) red question marks round the arrow
  f3  (m03) Dvaraka: Samba and his friends laughing
  f4  (m04-05) the sages arrive; the boys plot
  f5  (m06-07) Samba becomes a "woman" with a cloth bundle on the belly
  f6  (m08) the "woman" before the sages; "son or daughter?"
  f7  (m09-12) the sages' anger, a red flash, the club's ghost over the belly
  f8  (m13-14) the bundle opens: an iron club drops out
  f9  (m15-18) the king: the club ground to powder, thrown into the sea; one small piece left
  f10 (m19-21) the waves bring the powder back; sharp grass grows on the shore
  f11 (m22-24) years later: a fight on the shore, the grass turns into iron rods, the figures fade
  f12 (m25-27) the fish swallows the piece; the fishermen's net; a hunter fixes it on his arrow
  f13 (m28-30) Krishna under a tree; the hunter sees a deer; the arrow flies
  f14 (m31) the hunter weeps; Krishna blesses him
  f15 (m32) two plaques: the boys / the sages, a red ring alternating
"""
import math

import cairo

import camera_beats
import dharmavyadha_cast as DV
import jayadratha_cast  # noqa: F401  (jd_arrow)
import lrekha_cast  # noqa: F401  (lr_palace)
import puppet_cast  # noqa: F401  (mace, bow, tree)
import puppet_core as pc
from channel import SFX_KEEP, SFX_MIN_GAP
from poster import clamp, ease, prog
from puppet_core import INK, keyed, prop
from scenes_ashtavakra2 import hcard, label
from scenes_bhrigu import sage
from scenes_hanuman_curse import qmark
from scenes_jarasandha import RED, glow, motes, red_ring
from scenes_jayadratha import flash_at, tint
from scenes_kaikeyi import bharata, fig, kai, kekaya
from scenes_lakshman_rekha import sparkle
from scenes_mandhata import held, lights, warm
from scenes_nahusha import G
from scenes_ranchhod import krishna
from scenes_six_a import kacha
from scenes_six_c import sea
from shots import T

MISSES = set()
IRON = (0.42, 0.44, 0.50)

FIRST = {"f1": "m01", "f2": "m02", "f3": "m03", "f4": "m04", "f5": "m06", "f6": "m08", "f7": "m09", "f8": "m13",
         "f9": "m15", "f10": "m19", "f11": "m22", "f12": "m25", "f13": "m28", "f14": "m31", "f15": "m32"}

CUES = {
    "f1": (("P", "m01", "पैर", 0.25, (("t0", 0.3),)), ("T", "m01", "तीर", 0.4, (("P", 0.3),)),
           ("M", "m01", "मज़ाक", 0.75, (("T", 0.4),))),
    "f2": (("K", "m02", "कैसे", 0.8, (("t0", 0.6),)),),
    "f3": (("S", "m03", "साम्ब", 0.4, (("t0", 0.4),)), ("R", "m03", "शरारती", 0.85, (("S", 0.5),))),
    "f4": (("R", "m04", "ऋषि", 0.8, (("t0", 0.4),)), ("J", "m05", "मज़ाक", 0.75, (("R", 0.6),))),
    "f5": (("A", "m06", "औरत", 0.5, (("t0", 0.3),)), ("P", "m07", "पेट", 0.35, (("A", 0.6),)),
           ("G", "m07", "गर्भवती", 0.75, (("P", 0.5),))),
    "f6": (("B", "m08", "बेटा", 0.7, (("t0", 0.6),)), ("D", "m08", "बेटी", 0.9, (("B", 0.3),))),
    "f7": (("S", "m09", "समझ", 0.3, (("t0", 0.2),)), ("C", "m10", "श्राप", 0.6, (("S", 0.6),)),
           ("L", "m11", "लोहे", 0.35, (("C", 0.6),)), ("V", "m12", "वंश", 0.7, (("L", 0.8),))),
    "f8": (("K", "m13", "कपड़ा", 0.6, (("t0", 0.4),)), ("M", "m14", "मूसल", 0.85, (("K", 0.6),))),
    "f9": (("R", "m15", "राजा", 0.7, (("t0", 0.3),)), ("C", "m17", "चूरा", 0.4, (("R", 0.8),)),
           ("S", "m17", "समुद्र", 0.8, (("C", 0.6),)), ("T", "m18", "टुकड़ा", 0.35, (("S", 0.6),))),
    "f10": (("K", "m19", "खत्म", 0.7, (("t0", 0.4),)), ("L", "m20", "लहरें", 0.2, (("K", 0.5),)),
            ("G", "m21", "घास", 0.55, (("L", 0.8),))),
    "f11": (("S", "m22", "सालों", 0.15, (("t0", 0.1),)), ("L", "m22", "लड़", 0.85, (("S", 0.6),)),
            ("D", "m23", "डंडे", 0.85, (("L", 0.8),)), ("V", "m24", "वंश", 0.7, (("D", 0.6),))),
    "f12": (("F", "m25", "मछली", 0.75, (("t0", 0.5),)), ("N", "m26", "पकड़ी", 0.35, (("F", 0.6),)),
            ("L", "m26", "लोहा", 0.85, (("N", 0.5),)), ("A", "m27", "तीर", 0.75, (("L", 0.6),))),
    "f13": (("K", "m28", "पेड़", 0.6, (("t0", 0.4),)), ("H", "m29", "हिरन", 0.75, (("K", 0.6),)),
            ("A", "m30", "तीर", 0.3, (("H", 0.6),)), ("P", "m30", "पैर", 0.8, (("A", 0.4),))),
    "f14": (("R", "m31", "रोने", 0.25, (("t0", 0.2),)), ("D", "m31", "डरो", 0.6, (("R", 0.5),)),
            ("I", "m31", "इच्छा", 0.9, (("D", 0.4),))),
    "f15": (("L", "m32", "लड़कों", 0.35, (("t0", 0.6),)), ("R", "m32", "ऋषियों", 0.7, (("L", 0.4),))),
}


def cue(tl, line, word, frac):
    try:
        return T(tl, line, {"hi": word})
    except (KeyError, ValueError):
        MISSES.add((line, word))
        return T(tl, line, frac)


def cues(tl, shot):
    cache = getattr(tl, "_sm_cues", None)
    if cache is None:
        cache = tl._sm_cues = {}
    if shot not in cache:
        out = {"t0": T(tl, FIRST[shot])}
        for name, line, word, frac, cons in CUES[shot]:
            v = cue(tl, line, word, frac)
            for after, gap in cons:
                v = max(v, out[after] + gap)
            out[name] = v
        cache[shot] = out
    return cache[shot]


# ------------------------------------------------------------------ new leather sprites: the fish, the bundle


def _fish(cr):
    pc.spath(cr, [(-200, 0), (-120, -70), (40, -80), (150, -30), (190, 0), (150, 30), (40, 80), (-120, 70)])
    pts = pc.leather(cr, (0.36, 0.56, 0.78), 6, keep=True)
    pc.perforate(cr, pts, d=14, spacing=18, r=3.2)
    pc.poly(cr, [(180, 0), (290, -80), (260, 0), (290, 80)])
    pc.leather(cr, (0.30, 0.48, 0.70), 6)
    pc.almond_eye(cr, -120, -10, 46, 20, look=-1)
    for x in (-40, 20, 80):
        pc.ink(cr, [(x, -55), (x + 26, 0), (x, 55)], 4)


def _bundle(cr):
    pc.ell(cr, 0, 0, 120, 105)
    pts = pc.leather(cr, (0.98, 0.80, 0.55), 6, keep=True)
    pc.perforate(cr, pts, d=12, spacing=17, r=3.0)
    pc.ink(cr, [(-110, -20), (0, 10), (110, -20)], 4)


def _musal(cr):
    """The iron musal: a long, heavy iron rod, thicker at both ends, with iron bands (pivot at the grip)."""
    pc.poly(cr, [(-30, 40), (-38, 0), (-30, -380), (-44, -400), (-44, -450), (44, -450), (44, -400), (30, -380),
                 (38, 0), (30, 40)])
    pts = pc.leather(cr, IRON, 6, keep=True)
    pc.perforate(cr, pts, d=10, spacing=16, r=2.6)
    for y in (-40, -150, -260, -370):
        pc.band(cr, [(-40, y), (40, y)], 14, (0.62, 0.64, 0.70), holes=False, lw=3)


pc.register("sm_musal", (-50, -460, 50, 50), _musal)
pc.register("sm_fish", (-210, -90, 300, 90), _fish)
pc.register("sm_bundle", (-130, -115, 130, 115), _bundle)


# ------------------------------------------------------------------ people, sets, effects


def samba(cr, t, x, s=0.62, mood="calm", **kw):
    """Samba: the young student puppet (top-knot, white dhoti)."""
    kw.setdefault("feet", G)
    return kacha(cr, t, x, s, mood=mood, **kw)


def friend(cr, t, x, s=0.62, **kw):
    kw.setdefault("feet", G)
    return bharata(cr, t, x, s, **kw)


def disguised(cr, t, x, s=0.66, bundle=1.0, open_p=0.0, **kw):
    """Samba dressed as a woman (the queen puppet), a cloth bundle tied on the belly."""
    kw.setdefault("feet", G)
    kai(cr, t, x, s, **kw)
    if bundle > 0.01:
        side = -1 if kw.get("flip") else 1
        bx, by = x + 70 * s * side, kw["feet"] - 520 * s
        prop(cr, "sm_bundle", bx, by + 120 * s * ease(open_p), 0.75 * s, rot=0.5 * open_p * side,
             alpha=bundle * (1 - open_p))
    return x


def hunter(cr, t, x, s=0.6, bow=False, **kw):
    kw.setdefault("feet", G)
    if bow:
        arm = kw.get("front", (-1.5, -0.1))
        kw.setdefault("extra", {"dv_hus_armF_lo": held("bow", arm, 0.8)})
    return fig(cr, DV.HUS, "dv_hus", t, x, s, **kw)


def palace(cr, t, a=1.0):
    prop(cr, "lr_palace", 540, G + 10, 0.92, alpha=0.8 * a, blur=2)
    glow(cr, 540, G - 520, 540, 0.45 * a)


def shore(cr, t, level=1480):
    sea(cr, t, level, floor=H_SEA, x0=-120, x1=1200, rows=3)


H_SEA = 2050


def reeds(cr, t, p, x0=60, x1=1020, base=1470, iron=0.0, a=1.0):
    """Tall sharp grass growing to p (0..1); iron > 0 turns the blades dark and stiff (they became iron rods)."""
    if p <= 0.01 or a <= 0.01:
        return
    n = 26
    cr.save()
    for i in range(n):
        x = x0 + (x1 - x0) * (i + 0.5) / n + 12 * math.sin(i * 7.3)
        hgt = (220 + 160 * ((i * 37) % 7) / 6) * ease(clamp(p * 1.4 - 0.4 * (i % 5) / 5))
        if hgt < 2:
            continue
        lean = (0.0 if iron > 0.5 else 18 * math.sin(t * 1.2 + i)) + 8 * ((i % 3) - 1)
        col = tuple(g * (1 - iron) + c * iron for g, c in zip((0.30, 0.55, 0.22), IRON))
        cr.move_to(x - 9, base)
        cr.line_to(x + lean, base - hgt)
        cr.line_to(x + 9, base)
        cr.close_path()
        cr.set_source_rgba(*col, a)
        cr.fill_preserve()
        cr.set_source_rgba(*INK, a)
        cr.set_line_width(3)
        cr.stroke()
    cr.restore()


def dust(cr, t, x, y, r, n, a, col=IRON):
    if a <= 0.01:
        return
    cr.save()
    for i in range(n):
        ang = i * 2.399
        rr = r * math.sqrt((i + 0.5) / n)
        px, py = x + rr * math.cos(ang + 0.3 * t), y + rr * math.sin(ang + 0.3 * t) * 0.6
        cr.arc(px, py, 6 + 3 * (i % 3), 0, 2 * math.pi)
        cr.new_sub_path()
    cr.set_source_rgba(*col, 0.9 * a)
    cr.fill()
    cr.restore()


def flying_arrow(cr, t, t_a, x0, y0, x1, y1, dur=0.6, s=0.9, glow_tip=True):
    """The arrow (jd_arrow, tip at +x) flying from (x0, y0) to (x1, y1), starting at t_a; it stays when it lands."""
    if t < t_a:
        return
    u = ease(clamp((t - t_a) / dur))
    x, y = x0 + (x1 - x0) * u, y0 + (y1 - y0) * u
    rot = math.atan2(y1 - y0, x1 - x0)
    prop(cr, "jd_arrow", x - 360 * s * math.cos(rot), y - 360 * s * math.sin(rot), s, rot=rot)
    if glow_tip:
        sparkle(cr, x, y, 40, 0.8)


# ------------------------------------------------------------------ the shots


def s_hook(cr, t, tl, t0, t1):
    c = cues(tl, "f1")
    glow(cr, 540, 1100, 700, 0.5)
    ghost = prog(t, c["M"] - 0.3, 0.6)
    if ghost > 0.01:                                      # the iron club it came from, a faint ghost behind it
        prop(cr, "sm_musal", 540, 1300, 2.0, rot=0.3, alpha=0.35 * ghost, blur=10)
    x = keyed(t, [(0, 380.0), (0.05, 700.0)], dur=0.45, overshoot=1.2)    # in frame 0 already
    prop(cr, "jd_arrow", x - 700, 1050, 1.9, rot=-0.06)
    tip = (x - 700 + 366 * 1.9, 1050 - 0.06 * 366 * 1.9)
    warm(cr, tip[0], tip[1], 150, 0.6)
    sparkle(cr, tip[0], tip[1], 60 + 20 * math.sin(t * 6), 0.9)
    return dict(flash=flash_at(t, c["M"], 0.25))


def s_how(cr, t, tl, t0, t1):
    c = cues(tl, "f2")
    glow(cr, 540, 1100, 700, 0.45)
    prop(cr, "jd_arrow", 0, 1050, 1.9, rot=-0.06)
    samba(cr, t, 540, 0.5, mood="smile", feet=1620, alpha=prog(t, t0 + 0.3, 0.5), blur=4)

    def ui(cr_):
        for k, (x, y, sz) in enumerate(((220, 800, 160), (860, 780, 190))):
            qmark(cr_, t, c["K"] - 0.4 + 0.25 * k, x, y, sz)
    return dict(ui=ui)


def s_boys(cr, t, tl, t0, t1):
    c = cues(tl, "f3")
    palace(cr, t)
    laugh = t > c["R"] - 0.3
    friend(cr, t, 250, 0.62, front=(-1.4, -0.9) if laugh else (-0.32, -0.55), hits=[(c["R"], 0.6)])
    samba(cr, t, 540, 0.66, mood="smile", front=(-1.2, -0.8), hits=[(c["S"], 0.4)])
    friend(cr, t, 830, 0.6, flip=True, front=(-1.3, -1.0) if laugh else (-0.32, -0.55), hits=[(c["R"], 0.5)], ph=0.6)
    return {}


def s_sages(cr, t, tl, t0, t1):
    c = cues(tl, "f4")
    palace(cr, t, 0.6)
    a = prog(t, t0 + 0.2, 0.6)
    sage(cr, t, "rishi", 860, 0.72, mood="calm", flip=True, feet=G, alpha=a)
    sage(cr, t, "khag", 1010, 0.66, mood="calm", flip=True, feet=G, alpha=a * 0.9, blur=2)
    plot = t > c["J"] - 0.3
    samba(cr, t, 300, 0.62, mood="smile", front=(-0.6, -1.9) if plot else (-0.32, -0.55), hits=[(c["J"], 0.5)])
    friend(cr, t, 470, 0.6, flip=True, front=(-1.2, -0.6) if plot else (-0.32, -0.55), hits=[(c["J"], 0.4)])
    return {}


def s_dress(cr, t, tl, t0, t1):
    c = cues(tl, "f5")
    palace(cr, t)
    sw = prog(t, c["A"] - 0.1, 0.35)
    if sw < 1:
        samba(cr, t, 540, 0.66, mood="smile", alpha=1 - sw)
    if sw > 0:
        disguised(cr, t, 540, 0.66, bundle=prog(t, c["P"] - 0.1, 0.4), alpha=sw)
    if 0.02 < sw < 0.98 or abs(t - c["P"]) < 0.4:
        sparkle(cr, 560, G - 520, 140, 0.8)
    friend(cr, t, 220, 0.58, front=(-1.4, -0.9), hits=[(c["G"], 0.5)])
    return {}


def s_ask(cr, t, tl, t0, t1):
    c = cues(tl, "f6")
    palace(cr, t, 0.6)
    disguised(cr, t, 300, 0.64, head=0.15)
    friend(cr, t, 120, 0.58, front=(-1.5, -0.4), hits=[(c["B"], 0.5)])
    sage(cr, t, "rishi", 820, 0.74, mood="calm", flip=True, feet=G)

    def ui(cr_):
        hcard(cr_, t, c["B"] - 0.2, 560, 760, "बेटा", "या बेटी?")
    return dict(ui=ui)


def s_curse(cr, t, tl, t0, t1):
    c = cues(tl, "f7")
    palace(cr, t, 0.5)
    angry = t > c["S"] + 0.2
    disguised(cr, t, 300, 0.64, head=0.2 if angry else 0.0)
    sage(cr, t, "rishi", 800, 0.76, mood="angry" if angry else "calm", flip=True, feet=G,
         front=(-1.7, -0.2) if t > c["C"] - 0.2 else (-0.32, -0.55), hits=[(c["C"], 0.8)])
    ghost = prog(t, c["L"] - 0.2, 0.5)
    if ghost > 0.01:
        prop(cr, "sm_musal", 340, G - 340, 0.9, rot=0.1, alpha=0.55 * ghost, blur=4)
        warm(cr, 340, G - 520, 200, 0.4 * ghost)

    def ui(cr_):
        red_ring(cr_, 300, G - 430, 240, 470, prog(t, c["V"] - 0.2, 0.5), 10)
    return dict(ui=ui, flash=flash_at(t, c["C"], 0.45), night=0.15)


def s_reveal(cr, t, tl, t0, t1):
    c = cues(tl, "f8")
    palace(cr, t, 0.6)
    op = prog(t, c["K"] - 0.1, 0.5)
    disguised(cr, t, 420, 0.64, open_p=op, head=0.25 * op)
    shock = t > c["M"] - 0.3
    samba_x = 420
    if op > 0.3:                                          # the club drops out and lands
        fall = ease(clamp((t - c["K"] - 0.1) / 0.5))
        prop(cr, "sm_musal", samba_x + 140, G - 900 + 880 * fall, 0.9, rot=1.4 * fall)
        if fall >= 1:
            sparkle(cr, samba_x + 140, G - 40, 120 * clamp((t - c["K"] - 0.6) * 3), 0.9)
    friend(cr, t, 820, 0.6, flip=True, front=(-2.4, -0.4) if shock else (-1.2, -0.8), hits=[(c["M"], 0.8)])
    return dict(flash=flash_at(t, c["M"], 0.35))


def s_king(cr, t, tl, t0, t1):
    c = cues(tl, "f9")
    palace(cr, t, 0.5 + 0.5 * (1 - prog(t, c["S"] - 0.4, 0.6)))
    shore(cr, t, 1500 + 400 * (1 - prog(t, c["S"] - 0.6, 0.6)))
    kekaya(cr, t, 280, 0.72, feet=G, front=(-1.4, -0.6) if t > c["C"] - 0.3 else (-0.32, -0.55),
           hits=[(c["C"], 0.5), (c["S"], 0.6)])
    shrink = prog(t, c["C"] - 0.2, 1.2)
    if shrink < 1:
        prop(cr, "sm_musal", 700, G - 120, 0.9 * (1 - shrink) + 0.05, rot=1.5)
    dust(cr, t, 700 + 140 * prog(t, c["S"], 0.8), G - 140 + 260 * prog(t, c["S"], 0.8), 90, 40,
         prog(t, c["C"] - 0.1, 0.5))
    if t > c["T"] - 0.2:                                   # the one small piece that would not grind
        warm(cr, 860, G - 300, 90, 0.6)
        prop(cr, "sm_musal", 860, G - 300, 0.22, rot=0.8)
    return {}


def s_shore(cr, t, tl, t0, t1):
    c = cues(tl, "f10")
    glow(cr, 540, 1000, 700, 0.4)
    shore(cr, t, 1500)
    back = prog(t, c["L"] - 0.2, 1.2)
    dust(cr, t, 540, 1700 - 230 * back, 260, 60, 1 - prog(t, c["G"] - 0.2, 0.5))
    reeds(cr, t, prog(t, c["G"] - 0.3, 1.0), base=1480)
    return dict(night=0.1)


def s_fight(cr, t, tl, t0, t1):
    c = cues(tl, "f11")
    glow(cr, 540, 1000, 700, 0.4)
    shore(cr, t, 1500)
    iron = prog(t, c["D"] - 0.3, 0.5)
    reeds(cr, t, 1.0, base=1480, iron=iron, a=0.9)
    fade = prog(t, c["V"] - 0.2, 1.2)
    sw = math.sin(t * 5.0)
    arm1 = (-1.9 + 0.7 * sw, -0.4)
    arm2 = (-1.9 - 0.7 * sw, -0.4)
    rod = "sm_musal" if iron > 0.5 else None
    for x, flip, arm, fn in ((340, False, arm1, "kekaya"), (740, True, arm2, "hus")):
        ex = {f"{'kekaya' if fn == 'kekaya' else 'dv_hus'}_armF_lo": held(rod, arm, 0.7)} if rod else None
        kw = dict(feet=1480, flip=flip, front=arm if t > c["L"] - 0.2 else (-0.32, -0.55), alpha=1 - 0.9 * fade,
                  blur=10 * fade, rot=0.2 * fade * (1 if flip else -1))
        if ex:
            kw["extra"] = ex
        if fn == "kekaya":
            kekaya(cr, t, x, 0.62, **kw)
        else:
            fig(cr, DV.HUS, "dv_hus", t, x, 0.62, **kw)
    return dict(night=0.25)


def s_fish(cr, t, tl, t0, t1):
    c = cues(tl, "f12")
    glow(cr, 540, 1000, 700, 0.4)
    sea(cr, t, 700, floor=1500, rows=3)
    fx = 1100 - 700 * prog(t, t0, 2.0)
    swallow = prog(t, c["F"] - 0.4, 0.4)
    if t < c["N"]:
        if swallow < 1:
            warm(cr, 420, 1050, 80, 0.6)
            prop(cr, "sm_musal", 420, 1080, 0.22, rot=0.8)
        prop(cr, "sm_fish", fx, 1060, 0.9, flip=False)
    else:                                                  # caught in the net, then the hunter's arrow
        caught = prog(t, c["N"] - 0.1, 0.5)
        prop(cr, "sm_fish", 540, 1060 - 300 * caught, 0.9)
        cr.save()
        cr.set_source_rgba(*INK, 0.7 * caught)
        cr.set_line_width(4)
        for k in range(-6, 7):
            cr.move_to(540 + 60 * k, 860 - 300 * caught)
            cr.line_to(540 + 60 * k + 120, 1260 - 300 * caught)
            cr.move_to(540 + 60 * k + 120, 860 - 300 * caught)
            cr.line_to(540 + 60 * k, 1260 - 300 * caught)
        cr.stroke()
        cr.restore()
        if t > c["L"] - 0.2:
            warm(cr, 540, 760, 90, 0.7)
            prop(cr, "sm_musal", 540, 760, 0.25, rot=0.8)
        if t > c["A"] - 0.3:
            a = prog(t, c["A"] - 0.3, 0.4)
            hunter(cr, t, 820, 0.6, feet=1560, flip=True, alpha=a, front=(-1.5, -0.5))
            prop(cr, "jd_arrow", 200, 1300, 1.0, alpha=a)
            sparkle(cr, 200 + 366, 1300, 40, a)
    return {}


def s_tree(cr, t, tl, t0, t1):
    c = cues(tl, "f13")
    prop(cr, "tree", 800, G + 10, 0.85)
    warm(cr, 790, G - 420, 260, 0.6)
    krishna(cr, t, 800, 0.66, mood="calm", feet=G + 170, front=(-0.6, -0.9), rods=False)
    for k, x in enumerate((640, 760, 900)):               # a bush in front: Krishna sits behind it
        prop(cr, "c6_crop_green", x, G + 10, 1.1 + 0.1 * k, rot=0.02 * math.sin(t + k))
    deer = prog(t, c["H"] - 0.3, 0.4) * (1 - prog(t, c["A"] - 0.1, 0.3))
    if deer > 0.01:                                        # what the hunter thought he saw
        prop(cr, "deer_body", 800, G - 120, 0.6, alpha=0.5 * deer, blur=3)
    hunter(cr, t, 170, 0.6, bow=True, front=(-1.55, -0.05), hits=[(c["A"], 0.5)])
    flying_arrow(cr, t, c["A"], 260, G - 330, 720, G - 160, dur=0.45, s=0.6)
    return dict(flash=flash_at(t, c["P"], 0.25), night=0.15)


def s_bless(cr, t, tl, t0, t1):
    c = cues(tl, "f14")
    glow(cr, 700, G - 520, 560, 0.6)
    warm(cr, 720, G - 600, 360, 0.6 * prog(t, c["D"] - 0.3, 0.6))
    lights(cr, t, 720, G - 600, 300, 10, 0.7 * prog(t, c["D"] - 0.3, 0.6))
    krishna(cr, t, 720, 0.72, mood="smile" if t > c["D"] else "calm", flip=True,
            front=(-1.6, -0.9) if t > c["D"] - 0.2 else (-0.32, -0.55), hits=[(c["D"], 0.6)])
    hunter(cr, t, 290, 0.58, rot=0.35, front=(-0.75, -1.85), head=0.3)
    return {}


def s_end(cr, t, tl, t0, t1):
    c = cues(tl, "f15")
    cards = [(285, "लड़के?", "मज़ाक किया", c["L"]), (795, "ऋषि?", "श्राप दिया", c["R"])]

    def ui(cr_):
        for cx, big, small, tc in cards:
            hcard(cr_, t, tc - 0.2, cx, 760, big, small)
        tR = c["R"]
        if t > tR + 0.3:
            n = int((t - tR - 0.3) / 0.9)
            red_ring(cr_, cards[n % 2][0], 764, 240, 150, prog(t, tR + 0.3 + 0.9 * n, 0.35), 9)
    prop(cr, "jd_arrow", 150, 1450, 1.2, rot=-0.05)
    return dict(ui=ui)


# ------------------------------------------------------------------ labels


LABELS = {
    "f1": [(0.0, "कृष्ण को लगा तीर...", dict(y=330, size=96)),
           ("M", "एक मज़ाक से पैदा हुआ!", dict(y=330, size=96, col=RED, under=True))],
    "f2": [(0.1, "मज़ाक से तीर कैसे?", dict(y=330, size=104, col=RED))],
    "f3": [("S", "कृष्ण का बेटा साम्ब", dict(y=330, size=96)),
           ("R", "बहुत शरारती!", dict(y=330, size=110, col=RED))],
    "f4": [("R", "बड़े ऋषि आए", dict(y=330, size=110)),
           ("J", "चलो मज़ाक करें!", dict(y=330, size=104, col=RED))],
    "f5": [("A", "साम्ब बना औरत", dict(y=330, size=104)),
           ("G", "गर्भवती का नाटक", dict(y=330, size=100, col=RED, under=True))],
    "f6": [(0.1, "ऋषियों से सवाल", dict(y=330, size=100))],
    "f7": [("S", "ऋषि समझ गए", dict(y=330, size=104)),
           ("C", "श्राप = बद्दुआ", dict(y=330, size=110, col=RED)),
           ("L", "लोहे का मूसल पैदा होगा", dict(y=330, size=84)),
           ("V", "पूरा वंश खत्म होगा!", dict(y=330, size=96, col=RED, under=True))],
    "f8": [("K", "कपड़ा खोला...", dict(y=330, size=110)),
           ("M", "सच में मूसल!", dict(y=330, size=116, col=RED, under=True))],
    "f9": [("R", "राजा का उपाय", dict(y=330, size=104)),
           ("C", "मूसल का चूरा", dict(y=330, size=110)),
           ("S", "समुद्र में फेंका", dict(y=330, size=104)),
           ("T", "एक टुकड़ा बचा", dict(y=330, size=110, col=RED, under=True))],
    "f10": [("K", "श्राप खत्म?", dict(y=330, size=116)),
            ("L", "लहरें चूरा वापस लाईं", dict(y=330, size=90)),
            ("G", "चूरा बना नुकीली घास!", dict(y=330, size=90, col=RED, under=True))],
    "f11": [("S", "सालों बाद", dict(y=330, size=116)),
            ("D", "घास बनी लोहे के डंडे", dict(y=330, size=90, col=RED)),
            ("V", "पूरा वंश खत्म", dict(y=330, size=110, col=RED, under=True))],
    "f12": [("F", "टुकड़ा मछली के पेट में", dict(y=330, size=88)),
            ("L", "मछली के पेट से लोहा", dict(y=330, size=90)),
            ("A", "शिकारी के तीर की नोक!", dict(y=330, size=90, col=RED, under=True))],
    "f13": [("K", "पेड़ के नीचे कृष्ण", dict(y=330, size=100)),
            ("H", "पैर हिरन जैसा लगा", dict(y=330, size=96)),
            ("A", "वही तीर!", dict(y=330, size=120, col=RED, under=True))],
    "f14": [("D", "डरो मत", dict(y=330, size=120)),
            ("I", "ये मेरी ही इच्छा थी", dict(y=330, size=96, col=RED))],
    "f15": [(0.05, "गलती किसकी थी?", dict(y=330, size=104))],
}


def labels(cr, t, tl, bid, t1):
    specs = LABELS.get(bid, [])
    if not specs:
        return
    c = cues(tl, bid)
    starts = [c["t0"] + w if isinstance(w, (int, float)) else c[w] - 0.1 for w, _, _ in specs]
    if bid == "f1":
        starts[0] = -0.4                                   # fully on screen in frame 0
    for i, (_, text, kw) in enumerate(specs):
        kw = dict(kw)
        t_out = starts[i + 1] - 0.15 if i + 1 < len(starts) else t1 - 0.12
        label(cr, t, starts[i], text, t_out=t_out, **kw)


# ------------------------------------------------------------------ the cut list and the frame


PALACE = (1.0, 0.86, 0.60)
CURSE = (1.0, 0.62, 0.52)
SEA = (0.70, 0.84, 1.0)
GOLDC = (1.0, 0.86, 0.58)
FOREST = (0.86, 1.0, 0.78)

SHOTS = [
    ("f1", s_hook, dict(z=(1.0, 1.04), focus=(540, 1100), place=(GOLDC, 0.25))),
    ("f2", s_how, dict(z=(1.0, 1.04), focus=(540, 1100), place=(GOLDC, 0.25))),
    ("f3", s_boys, dict(z=(1.15, 1.2), focus=(540, 1720), place=(PALACE, 0.3))),
    ("f4", s_sages, dict(z=(1.15, 1.2), focus=(600, 1720), place=(PALACE, 0.3))),
    ("f5", s_dress, dict(z=(1.2, 1.24), focus=(540, 1720), place=(PALACE, 0.3))),
    ("f6", s_ask, dict(z=(1.1, 1.14), focus=(540, 1650), place=(PALACE, 0.3))),
    ("f7", s_curse, dict(z=(1.12, 1.16), focus=(540, 1680), place=(CURSE, 0.35))),
    ("f8", s_reveal, dict(z=(1.15, 1.2), focus=(540, 1700), place=(PALACE, 0.3))),
    ("f9", s_king, dict(z=(1.05, 1.1), focus=(540, 1600), place=(PALACE, 0.25))),
    ("f10", s_shore, dict(z=(1.0, 1.04), focus=(540, 1400), place=(SEA, 0.3))),
    ("f11", s_fight, dict(z=(1.05, 1.08), focus=(540, 1300), place=(CURSE, 0.35))),
    ("f12", s_fish, dict(z=(1.0, 1.04), focus=(540, 1100), place=(SEA, 0.3))),
    ("f13", s_tree, dict(z=(1.1, 1.14), focus=(540, 1650), place=(FOREST, 0.3))),
    ("f14", s_bless, dict(z=(1.15, 1.2), focus=(540, 1650), place=(GOLDC, 0.3))),
    ("f15", s_end, dict(z=(1.0, 1.03), focus=(540, 1000), frames=[(1.0, (540, 1000))])),   # cards: stay wide
]


def shot_at(t, tl):
    cache = getattr(tl, "_sm_shots", None)
    if cache is None:
        starts = [0.0]
        for bid, _, _ in SHOTS[1:]:
            starts.append(max(T(tl, FIRST[bid]) - 0.12, starts[-1] + 0.5))
        cache = tl._sm_shots = starts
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
    """Sparse sounds, at least SFX_MIN_GAP apart: shimmer on the arrow's tip, a hit on the curse, a damaru as the
    club drops out, a conch as the clan falls, shimmer on the arrowhead, a bell on the closing question."""
    c = {b: cues(tl, b) for b in CUES}
    t_end = min(c["f15"]["R"], tl["m32"].end - 0.05)
    want = [(c["f1"]["M"], "shimmer", 0), (c["f7"]["C"], "hit", 0), (t_end, "bell", 0),
            (c["f8"]["M"], "damaru", 0), (c["f11"]["V"], "conch", 0), (c["f13"]["A"], "shimmer", 0)]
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
