"""Scenes for videos/ekalavya.py: Ekalavya, the clay guru, the seven arrows and the thumb (Mahabharata, Adi Parva),
in Togalu Gombeyaata shadow puppets drawn in code. Frame 0 is the claim: a barking dog with seven arrows filling its
open mouth, unhurt. Ekalavya is the forest archer (Lakshmana's puppet, no crown); Arjuna is the crowned archer
(scenes_jayadratha.arjuna); Drona is the sage. Short Hindi labels; forest green, ashram gold, a red beat for the
demand.

Respect: no wound, no blood. The thumb is shown as an offering of light on a leaf; Drona is stern, not a villain
cartoon; the end is a fair two-sided question.

Shot list
  k1  HOOK (e01): the dog, mouth open, seven arrows in it, unhurt
  k2  (e02) the same, red question marks
  k3  (e03) the forest boy with his bow
  k4  (e04-05) the ashram: Drona teaching Arjuna; Ekalavya comes
  k5  (e06-07) Drona's hand says no; the princes ahead
  k6  (e08-10) the forest: a clay image of Drona; Ekalavya bows, then shoots arrows into a tree
  k7  (e11-12) the dog barks at him; seven arrows fly into its mouth
  k8  (e13-14) the dog runs to Arjuna; Arjuna stunned
  k9  (e15) Arjuna complains to Drona
  k10 (e16-19) the forest: Ekalavya touches Drona's feet; "guru dakshina"
  k11 (e20) GUESS: Drona, a red "?"
  k12 (e21-22) the demand: a plaque "दाएँ हाथ का अँगूठा"
  k13 (e23-24) Ekalavya smiles and offers it (a light on a leaf); then his arrow falls short
  k14 (e25) Arjuna happy, bow raised
  k15 (e26) Drona alone in red light: "निर्दयी शब्द"
  k16 (e27) two plaques, a red ring alternating
"""
import math

import camera_beats
import lrekha_cast  # noqa: F401  (lr_bigleaf, trees)
import puppet_core as pc
from channel import SFX_KEEP, SFX_MIN_GAP
from poster import clamp, ease, prog
from puppet_core import INK, hop_walk, prop
from scenes_ashtavakra2 import hcard, label
from scenes_bhrigu import sage
from scenes_hanuman_curse import qmark
from scenes_jarasandha import RED, glow, motes, red_ring, walk_legs
from scenes_jayadratha import arjuna, flash_at, tint
from scenes_lakshman_rekha import sparkle
from scenes_mandhata import held, lights, warm
from scenes_six_a import kacha
from scenes_mrityu import soul
from scenes_nahusha import G
from shots import T

MISSES = set()
CLAY = (0.66, 0.45, 0.28)
FUR = (0.80, 0.60, 0.36)

FIRST = {"k1": "e01", "k2": "e02", "k3": "e03", "k4": "e04", "k5": "e06", "k6": "e08", "k7": "e11", "k8": "e13",
         "k9": "e15", "k10": "e16", "k11": "e20", "k12": "e21", "k13": "e23", "k14": "e25", "k15": "e26",
         "k16": "e27"}

CUES = {
    "k1": (("S", "e01", "सात", 0.45, (("t0", 0.3),)), ("K", "e01", "खरोंच", 0.8, (("S", 0.5),))),
    "k2": (("K", "e02", "किसने", 0.7, (("t0", 0.5),)),),
    "k3": (("E", "e03", "एकलव्य", 0.4, (("t0", 0.3),)), ("N", "e03", "निषाद", 0.7, (("E", 0.5),))),
    "k4": (("D", "e04", "द्रोणाचार्य", 0.7, (("t0", 0.5),)), ("A", "e05", "अर्जुन", 0.4, (("D", 0.6),))),
    "k5": (("M", "e06", "मना", 0.8, (("t0", 0.5),)), ("F", "e07", "डर", 0.3, (("M", 0.6),)),
           ("O", "e07", "आगे", 0.85, (("F", 0.8),))),
    "k6": (("H", "e08", "हार", 0.5, (("t0", 0.2),)), ("C", "e09", "मूर्ति", 0.85, (("H", 0.6),)),
           ("P", "e10", "अभ्यास", 0.8, (("C", 0.8),))),
    "k7": (("B", "e11", "भौंकने", 0.85, (("t0", 0.8),)), ("S", "e12", "सात", 0.65, (("B", 0.6),))),
    "k8": (("L", "e13", "लौटा", 0.85, (("t0", 0.5),)), ("H", "e14", "हैरान", 0.3, (("L", 0.4),)),
           ("Q", "e14", "अच्छा", 0.85, (("H", 0.6),))),
    "k9": (("K", "e15", "कहा", 0.4, (("t0", 0.4),)), ("B", "e15", "बराबर", 0.8, (("K", 0.5),))),
    "k10": (("P", "e17", "पैर", 0.7, (("t0", 1.0),)), ("D", "e18", "दक्षिणा", 0.55, (("P", 0.6),)),
            ("F", "e18", "फीस", 0.9, (("D", 0.4),)), ("Y", "e19", "दूँगा", 0.85, (("F", 0.6),))),
    "k11": (("Q", "e20", "माँगा", 0.8, (("t0", 0.3),)),),
    "k12": (("A", "e21", "अँगूठा", 0.75, (("t0", 0.5),)), ("B", "e22", "धनुष", 0.6, (("A", 0.6),))),
    "k13": (("M", "e23", "मुस्कुराते", 0.3, (("t0", 0.2),)), ("G", "e23", "दे", 0.85, (("M", 0.6),)),
            ("F", "e24", "फुर्ती", 0.7, (("G", 0.6),))),
    "k14": (("J", "e25", "जलन", 0.55, (("t0", 0.6),)), ("K", "e25", "खुश", 0.85, (("J", 0.4),))),
    "k15": (("N", "e26", "निर्दयी", 0.8, (("t0", 0.6),)),),
    "k16": (("S", "e27", "सही", 0.35, (("t0", 0.5),)), ("N", "e27", "नाइंसाफ़ी", 0.65, (("S", 0.4),))),
}


def cue(tl, line, word, frac):
    try:
        return T(tl, line, {"hi": word})
    except (KeyError, ValueError):
        MISSES.add((line, word))
        return T(tl, line, frac)


def cues(tl, shot):
    cache = getattr(tl, "_ek_cues", None)
    if cache is None:
        cache = tl._ek_cues = {}
    if shot not in cache:
        out = {"t0": T(tl, FIRST[shot])}
        for name, line, word, frac, cons in CUES[shot]:
            v = cue(tl, line, word, frac)
            for after, gap in cons:
                v = max(v, out[after] + gap)
            out[name] = v
        cache[shot] = out
    return cache[shot]


# ------------------------------------------------------------------ the dog (new leather sprites)


def _dog_body(cr):
    pc.spath(cr, [(-330, -40), (-250, -150), (-40, -170), (150, -170), (230, -150), (250, -60), (200, 0),
                  (-260, 10)])
    pts = pc.leather(cr, FUR, 6, keep=True)
    pc.perforate(cr, pts, d=14, spacing=19, r=3.2)
    for x0, k in ((-250, 1), (-150, -1), (110, 1), (200, -1)):         # legs
        pc.poly(cr, [(x0 - 22, -10), (x0 + 22, -10), (x0 + 18 + 10 * k, 190), (x0 - 18 + 10 * k, 190)])
        pc.leather(cr, FUR, 6)
    pc.spath(cr, [(-320, -90), (-420, -200), (-440, -260), (-400, -210)], closed=True)     # tail
    pc.leather(cr, FUR, 6)
    pc.band(cr, [(160, -160), (230, -40)], 26, RED, holes=True, lw=4)                     # collar


def _dog_head(cr, open_=0.0):
    """Head pivot at the neck (0, 0), facing +x; open_ 0..1 drops the lower jaw."""
    a = 0.55 * open_
    cr.save()
    cr.translate(60, 25)                                                                  # the jaw hinge
    cr.rotate(a)
    cr.translate(-60, -25)
    pc.poly(cr, [(40, 20), (250, 10), (270, 40), (60, 70)])                               # lower jaw
    pc.leather(cr, FUR, 6)
    cr.restore()
    pc.spath(cr, [(-40, 30), (-60, -90), (20, -160), (120, -150), (250, -60), (290, -20), (250, 15), (60, 25)])
    pts = pc.leather(cr, FUR, 6, keep=True)
    pc.perforate(cr, pts, d=12, spacing=17, r=3.0)
    pc.spath(cr, [(10, -150), (-30, -260), (60, -190)], closed=True)                     # ear
    pc.leather(cr, (0.55, 0.36, 0.20), 6)
    pc.almond_eye(cr, 120, -90, 50, 22, look=1)
    pc.ell(cr, 285, -30, 18, 14)                                                         # nose
    cr.set_source_rgb(*INK)
    cr.fill()
    if open_ > 0.2:                                                                       # the open mouth's dark
        cr.save()
        cr.translate(60, 25)
        cr.rotate(a * 0.5)
        cr.translate(-60, -25)
        pc.poly(cr, [(70, 22), (250, 12), (250, 30), (70, 40)])
        cr.set_source_rgb(0.30, 0.06, 0.04)
        cr.fill()
        cr.restore()


pc.register("ek_dog_body", (-450, -280, 270, 200), _dog_body)
pc.register("ek_dog_head", (-80, -280, 310, 230), lambda cr: _dog_head(cr, 0.0))
pc.register("ek_dog_head_open", (-80, -280, 310, 230), lambda cr: _dog_head(cr, 1.0))


def mouth_xy(x, y, s, flip=False):
    """Where the open mouth is, for a dog drawn by dog(x, y, s)."""
    k = -1 if flip else 1
    return x + k * 470 * s, y - 305 * s


def dog(cr, t, x, y, s, open_=False, arrows=0, flip=False, alpha=1.0, blur=0.0, walk=0.0):
    """The princes' dog standing at (x, y) (feet), facing right (left with flip); `arrows` = how many of the seven
    arrows sit in its open mouth (shafts fanned out, fletchings outside)."""
    k = -1 if flip else 1
    bob = 8 * abs(math.sin(walk * math.pi)) if walk else 0.0
    prop(cr, "ek_dog_body", x, y - 190 * s - bob, s, flip=flip, alpha=alpha, blur=blur)
    prop(cr, "ek_dog_head_open" if open_ else "ek_dog_head", x + k * 210 * s, y - 330 * s - bob, s, flip=flip,
         alpha=alpha, blur=blur, rot=-0.08 * k)
    mx, my = mouth_xy(x, y - bob, s, flip)
    for i in range(arrows):
        ang = (i - 3) * 0.12 if not flip else math.pi - (i - 3) * 0.12   # sticking OUT of the mouth, forward
        L = 280 * s
        ex, ey = mx + L * math.cos(ang), my + L * math.sin(ang)
        cr.save()
        cr.set_source_rgba(*INK, alpha)
        cr.set_line_width(10 * s + 3)
        cr.move_to(mx, my)
        cr.line_to(ex, ey)
        cr.stroke()
        cr.set_source_rgba(0.93, 0.24, 0.12, alpha)                       # the fletching
        cr.move_to(ex, ey)
        cr.line_to(ex + 40 * s * math.cos(ang + 0.5), ey + 40 * s * math.sin(ang + 0.5))
        cr.line_to(ex + 60 * s * math.cos(ang), ey + 60 * s * math.sin(ang))
        cr.line_to(ex + 40 * s * math.cos(ang - 0.5), ey + 40 * s * math.sin(ang - 0.5))
        cr.close_path()
        cr.fill()
        cr.restore()


# ------------------------------------------------------------------ people, sets


def ekalavya(cr, t, x, s=0.66, **kw):
    """Ekalavya: the forest boy (the young student puppet: top-knot, no crown) with a bow in his back hand, so he
    never looks like the crowned prince Arjuna."""
    kw.setdefault("feet", G)
    back = kw.get("backa", (0.3, -0.25))
    kw.setdefault("extra", {"sx_kacha_armB_lo": held("bow", back, 0.75)})
    return kacha(cr, t, x, s * 1.05, **kw)


def drona(cr, t, x, s=0.74, mood="calm", **kw):
    kw.setdefault("feet", G)
    return sage(cr, t, "rishi", x, s, mood=mood, **kw)


def prince(cr, t, x, s=0.7, **kw):
    kw.setdefault("feet", G)
    return arjuna(cr, t, x, s, **kw)


def forest(cr, t, a=1.0):
    for x, s_, b in ((120, 0.8, 6), (960, 0.9, 6), (540, 0.6, 12)):
        prop(cr, "tree", x, G + 20, s_, rot=0.005 * math.sin(t * 0.4 + x), alpha=0.7 * a, blur=b)
    glow(cr, 540, G - 520, 560, 0.4 * a)


def ashram(cr, t, a=1.0):
    prop(cr, "lr_hut", 860, G + 8, 0.75, alpha=0.6 * a, blur=2)
    glow(cr, 540, G - 520, 560, 0.45 * a)


def clay_drona(cr, t, x, s=0.7, a=1.0):
    """The clay image of Drona on a mound: the sage puppet, tinted clay, no rods."""
    cr.save()
    pc.ell(cr, x, G + 10, 220 * s / 0.7, 60)
    cr.set_source_rgba(*CLAY, 0.9 * a)
    cr.fill()
    cr.push_group()
    sage(cr, t, "rishi", x, s, mood="calm", feet=G - 30, rods=False, flip=True)
    pat = cr.pop_group()
    cr.set_source(pat)
    cr.paint_with_alpha(0.6 * a)
    cr.set_source_rgba(*CLAY, 0.55 * a)
    cr.mask(pat)
    cr.restore()


# ------------------------------------------------------------------ the shots


def s_hook(cr, t, tl, t0, t1):
    c = cues(tl, "k1")
    glow(cr, 540, 1150, 700, 0.5)
    n = 7                                                  # all seven in frame 0: the claim itself
    dog(cr, t, 200, 1520, 1.0, open_=True, arrows=n)
    mx, my = mouth_xy(200, 1520, 1.0)
    if t > c["K"] - 0.2:
        sparkle(cr, mx, my, 100 * clamp((t - c["K"] + 0.2) * 3), 1.0)
    return dict(flash=flash_at(t, c["S"], 0.2))


def s_who(cr, t, tl, t0, t1):
    c = cues(tl, "k2")
    glow(cr, 540, 1150, 700, 0.45)
    dog(cr, t, 200, 1520, 1.0, open_=True, arrows=7)

    def ui(cr_):
        for k, (x, y, sz) in enumerate(((240, 760, 160), (860, 720, 190))):
            qmark(cr_, t, c["K"] - 0.4 + 0.25 * k, x, y, sz)
    return dict(ui=ui)


def s_boy(cr, t, tl, t0, t1):
    c = cues(tl, "k3")
    forest(cr, t)
    ekalavya(cr, t, 540, 0.72, front=(-1.2, -0.7) if t > c["N"] - 0.3 else (-0.32, -0.55), hits=[(c["E"], 0.4)])
    return {}


def s_ashram(cr, t, tl, t0, t1):
    c = cues(tl, "k4")
    ashram(cr, t)
    drona(cr, t, 560, 0.74, flip=True, front=(-1.4, -0.6), hits=[(c["A"], 0.4)])
    prince(cr, t, 860, 0.66, bow="carry", alpha=prog(t, c["A"] - 0.4, 0.4))
    x, bob, rock, ph = hop_walk(t, t0, t0 + 2.0, -150, 220, 0.42)
    ekalavya(cr, t, x, 0.66, legs=walk_legs(ph), rot=rock, y=G - 434 * 0.66 + bob)
    return {}


def s_no(cr, t, tl, t0, t1):
    c = cues(tl, "k5")
    ashram(cr, t)
    no = t > c["M"] - 0.3
    drona(cr, t, 600, 0.76, mood="angry" if no else "calm", flip=True,
          front=(-2.6, -0.1) if no else (-0.32, -0.55), hits=[(c["M"], 0.6)])
    ekalavya(cr, t, 260, 0.66, head=0.25 if no else 0.0, front=(-0.75, -1.85) if not no else (-0.2, -0.3))
    prince(cr, t, 900, 0.62, bow="carry", alpha=0.5 + 0.5 * prog(t, c["O"] - 0.3, 0.4),
           blur=3 * (1 - prog(t, c["O"] - 0.3, 0.4)))
    return {}


def s_clay(cr, t, tl, t0, t1):
    c = cues(tl, "k6")
    forest(cr, t)
    clay_drona(cr, t, 780, 0.7, prog(t, c["C"] - 0.6, 0.6))
    shoot = t > c["P"] - 0.2
    if not shoot:
        ekalavya(cr, t, 340, 0.68, rot=0.22 * prog(t, c["C"], 0.4), front=(-0.75, -1.85))
    else:                                                  # practice: arrows thud into a tree, one by one
        ekalavya(cr, t, 340, 0.68, front=(-1.6, 0.0), hits=[(c["P"], 0.4)])
        n = min(6, int((t - c["P"] + 0.2) / 0.5) + 1)
        for i in range(n):
            y = G - 760 + 60 * i
            pc.ink(cr, [(30, y), (130, y + 4)], 6)
            sparkle(cr, 130, y + 4, 25, 0.6)
    return {}


def s_bark(cr, t, tl, t0, t1):
    c = cues(tl, "k7")
    forest(cr, t, 0.7)
    barking = t < c["S"] and int(t * 6) % 2 == 0
    arrows = 0 if t < c["S"] else min(7, int((t - c["S"]) / 0.12) + 1)
    dog(cr, t, 840, G, 0.8, open_=barking or arrows > 0, arrows=arrows, flip=True)
    ekalavya(cr, t, 170, 0.62, front=(-1.6, 0.0) if t > c["S"] - 0.3 else (-0.32, -0.55), hits=[(c["S"], 0.5)])
    return dict(flash=flash_at(t, c["S"], 0.25))


def s_arjuna(cr, t, tl, t0, t1):
    c = cues(tl, "k8")
    ashram(cr, t, 0.7)
    u = prog(t, t0, 1.6)
    dog(cr, t, 40 + 200 * u, G, 0.75, open_=True, arrows=7, walk=t * 3 if u < 1 else 0.0)
    shocked = t > c["H"] - 0.2
    prince(cr, t, 860, 0.72, bow="carry", head=-0.15 if shocked else 0.0,
           front=(-2.3, -0.5) if shocked else (-0.32, -0.55), hits=[(c["H"], 0.7)])
    return {}


def s_complain(cr, t, tl, t0, t1):
    c = cues(tl, "k9")
    ashram(cr, t)
    prince(cr, t, 300, 0.72, bow="carry", front=(-1.5, -0.4), hits=[(c["K"], 0.5), (c["B"], 0.5)])
    drona(cr, t, 760, 0.76, flip=True, mood="shock" if t > c["B"] else "calm")
    return {}


def s_visit(cr, t, tl, t0, t1):
    c = cues(tl, "k10")
    forest(cr, t)
    bow_ = prog(t, c["P"] - 0.3, 0.4) * (1 - prog(t, c["D"] - 0.4, 0.4))
    ekalavya(cr, t, 300, 0.66, rot=0.35 * bow_, front=(-0.75, -1.85) if t > c["Y"] - 0.3 else (-0.32, -0.55),
             hits=[(c["Y"], 0.4)])
    drona(cr, t, 700, 0.76, flip=True, front=(-1.4, -0.6) if t > c["D"] - 0.3 else (-0.32, -0.55),
          hits=[(c["D"], 0.5)])
    prince(cr, t, 950, 0.6, bow="carry", alpha=0.85)
    return {}


def s_guess(cr, t, tl, t0, t1):
    c = cues(tl, "k11")
    glow(cr, 540, 1250, 520, 0.4)
    drona(cr, t, 540, 0.9, mood="calm", feet=G + 120)

    def ui(cr_):
        qmark(cr_, t, c["Q"] - 0.2, 830, 900, 230)
    return dict(ui=ui, night=0.3)


def s_demand(cr, t, tl, t0, t1):
    c = cues(tl, "k12")
    glow(cr, 540, 1250, 560, 0.4)
    drona(cr, t, 760, 0.8, mood="angry", flip=True, front=(-1.6, -0.3), hits=[(c["A"], 0.6)])
    ekalavya(cr, t, 280, 0.66, head=0.2 if t > c["A"] else 0.0)

    def ui(cr_):
        hcard(cr_, t, c["A"] - 0.3, 540, 930, "अँगूठा", "दाएँ हाथ का")
    return dict(ui=ui, flash=flash_at(t, c["A"], 0.35), night=0.2)


def s_give(cr, t, tl, t0, t1):
    c = cues(tl, "k13")
    forest(cr, t, 0.8)
    give = prog(t, c["G"] - 0.3, 0.5)
    drona(cr, t, 760, 0.76, flip=True)
    if t < c["F"] - 0.3:
        ekalavya(cr, t, 330, 0.66, rot=0.25 * give, front=(-1.4, -0.9))
        lx = 480 + 110 * give                             # the offering: a small light held out to the guru
        warm(cr, lx, G - 500, 120, 0.6 * give)
        soul(cr, t, lx, G - 500, 0.7, give)
    else:                                                  # his next arrow falls short
        ekalavya(cr, t, 330, 0.66, front=(-1.6, 0.0))
        u = prog(t, c["F"] - 0.3, 0.9)
        ax, ay = 460 + 320 * u, G - 540 + 380 * u * u
        pc.ink(cr, [(ax - 90, ay - 30 * u), (ax, ay)], 6)
    return {}


def s_happy(cr, t, tl, t0, t1):
    c = cues(tl, "k14")
    ashram(cr, t)
    warm(cr, 540, G - 600, 360, 0.5 * prog(t, c["K"] - 0.3, 0.5))
    prince(cr, t, 540, 0.8, bow="raise" if t > c["K"] - 0.3 else "carry", hits=[(c["K"], 0.6)])
    return {}


def s_cruel(cr, t, tl, t0, t1):
    c = cues(tl, "k15")
    glow(cr, 540, 1250, 520, 0.35)
    drona(cr, t, 540, 0.9, mood="calm", feet=G + 120)
    return dict(night=0.25, flash=flash_at(t, c["N"], 0.25))


def s_end(cr, t, tl, t0, t1):
    c = cues(tl, "k16")
    cards = [(285, "द्रोण", "सही थे?", c["S"]), (795, "एकलव्य", "से नाइंसाफ़ी?", c["N"])]

    def ui(cr_):
        for cx, big, small, tc in cards:
            hcard(cr_, t, tc - 0.2, cx, 760, big, small)
        tN = c["N"]
        if t > tN + 0.3:
            n = int((t - tN - 0.3) / 0.9)
            red_ring(cr_, cards[n % 2][0], 764, 240, 150, prog(t, tN + 0.3 + 0.9 * n, 0.35), 9)
    dog(cr, t, 330, 1640, 0.6, open_=True, arrows=7, alpha=0.8)
    return dict(ui=ui)


# ------------------------------------------------------------------ labels


LABELS = {
    "k1": [(0.0, "कुत्ते के मुँह में 7 तीर", dict(y=330, size=96)),
           ("K", "और खरोंच तक नहीं!", dict(y=330, size=104, col=RED, under=True))],
    "k2": [(0.1, "किसने सिखाया?", dict(y=330, size=116, col=RED))],
    "k3": [("E", "एकलव्य", dict(y=330, size=124, col=RED)),
           ("N", "जंगल के निषाद राजा का बेटा", dict(y=330, size=76))],
    "k4": [("D", "गुरु द्रोणाचार्य", dict(y=330, size=108)),
           ("A", "राजकुमारों के गुरु", dict(y=330, size=100))],
    "k5": [("M", "द्रोण: मना!", dict(y=330, size=116, col=RED)),
           ("F", "डर: राजकुमारों से आगे निकल जाएगा", dict(y=330, size=66))],
    "k6": [("H", "हार नहीं मानी", dict(y=330, size=108)),
           ("C", "मिट्टी की मूर्ति = गुरु", dict(y=330, size=92)),
           ("P", "रोज़ अकेले अभ्यास", dict(y=330, size=100, col=RED))],
    "k7": [("B", "भौंकता कुत्ता", dict(y=330, size=110)),
           ("S", "मुँह बंद होने से पहले 7 तीर!", dict(y=330, size=80, col=RED, under=True))],
    "k8": [("H", "अर्जुन हैरान!", dict(y=330, size=112)),
           ("Q", "मुझसे भी अच्छा?", dict(y=330, size=108, col=RED))],
    "k9": [("K", "आपने कहा था...", dict(y=330, size=108)),
           ("B", "कोई मेरे बराबर नहीं होगा!", dict(y=330, size=84, col=RED))],
    "k10": [("P", "गुरु के पैर छुए", dict(y=330, size=104)),
            ("D", "गुरु दक्षिणा = गुरु की फीस", dict(y=330, size=84)),
            ("Y", "जो माँगेंगे, दूँगा", dict(y=330, size=100, col=RED))],
    "k11": [(0.05, "सोचिए...", dict(y=330, size=110)),
            ("Q", "द्रोण ने क्या माँगा?", dict(y=330, size=100, col=RED, under=True))],
    "k12": [("A", "दाएँ हाथ का अँगूठा!", dict(y=330, size=100, col=RED)),
            ("B", "बिना अँगूठे, धनुष नहीं", dict(y=330, size=92))],
    "k13": [("M", "मुस्कुराते हुए दे दिया", dict(y=330, size=88, col=RED)),
            ("F", "फुर्ती नहीं रही", dict(y=330, size=108))],
    "k14": [("J", "अर्जुन की जलन खत्म", dict(y=330, size=96)),
            ("K", "अर्जुन खुश", dict(y=330, size=116, col=RED))],
    "k15": [(0.05, "पर महाभारत कहती है...", dict(y=330, size=90)),
            ("N", "निर्दयी शब्द!", dict(y=330, size=120, col=RED, under=True))],
    "k16": [(0.05, "आप क्या कहते हो?", dict(y=330, size=100))],
}


def labels(cr, t, tl, bid, t1):
    specs = LABELS.get(bid, [])
    if not specs:
        return
    c = cues(tl, bid)
    starts = [c["t0"] + w if isinstance(w, (int, float)) else c[w] - 0.1 for w, _, _ in specs]
    if bid == "k1":
        starts[0] = -0.4                                   # fully on screen in frame 0
    for i, (_, text, kw) in enumerate(specs):
        kw = dict(kw)
        t_out = starts[i + 1] - 0.15 if i + 1 < len(starts) else t1 - 0.12
        label(cr, t, starts[i], text, t_out=t_out, **kw)


# ------------------------------------------------------------------ the cut list and the frame


FOREST = (0.86, 1.0, 0.78)
ASHRAM = (1.0, 0.86, 0.60)
REDC = (1.0, 0.62, 0.52)
GOLDC = (1.0, 0.86, 0.58)

SHOTS = [
    ("k1", s_hook, dict(z=(1.0, 1.04), focus=(540, 1200), place=(GOLDC, 0.25))),
    ("k2", s_who, dict(z=(1.0, 1.04), focus=(540, 1200), place=(GOLDC, 0.25))),
    ("k3", s_boy, dict(z=(1.15, 1.2), focus=(540, 1700), place=(FOREST, 0.3))),
    ("k4", s_ashram, dict(z=(1.12, 1.16), focus=(540, 1700), place=(ASHRAM, 0.3))),
    ("k5", s_no, dict(z=(1.12, 1.16), focus=(560, 1700), place=(ASHRAM, 0.3))),
    ("k6", s_clay, dict(z=(1.1, 1.14), focus=(540, 1650), place=(FOREST, 0.3))),
    ("k7", s_bark, dict(z=(1.1, 1.14), focus=(500, 1650), place=(FOREST, 0.3))),
    ("k8", s_arjuna, dict(z=(1.12, 1.16), focus=(560, 1700), place=(ASHRAM, 0.3))),
    ("k9", s_complain, dict(z=(1.15, 1.2), focus=(540, 1700), place=(ASHRAM, 0.3))),
    ("k10", s_visit, dict(z=(1.1, 1.14), focus=(560, 1680), place=(FOREST, 0.3))),
    ("k11", s_guess, dict(z=(1.0, 1.04), focus=(540, 1300), place=(REDC, 0.3),
                          frames=[(1.0, (540, 1300)), (1.12, (540, 1200))])),
    ("k12", s_demand, dict(z=(1.1, 1.14), focus=(540, 1650), place=(REDC, 0.35))),
    ("k13", s_give, dict(z=(1.12, 1.16), focus=(540, 1680), place=(FOREST, 0.3))),
    ("k14", s_happy, dict(z=(1.12, 1.16), focus=(540, 1700), place=(ASHRAM, 0.3))),
    ("k15", s_cruel, dict(z=(1.0, 1.04), focus=(540, 1300), place=(REDC, 0.35),
                          frames=[(1.0, (540, 1300)), (1.14, (540, 1150))])),
    ("k16", s_end, dict(z=(1.0, 1.03), focus=(540, 1000), frames=[(1.0, (540, 1000))])),   # cards: stay wide
]


def shot_at(t, tl):
    cache = getattr(tl, "_ek_shots", None)
    if cache is None:
        starts = [0.0]
        for bid, _, _ in SHOTS[1:]:
            starts.append(max(T(tl, FIRST[bid]) - 0.12, starts[-1] + 0.5))
        cache = tl._ek_shots = starts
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
    """Sparse sounds, at least SFX_MIN_GAP apart: shimmer on the seven arrows (hook), a hit on Drona's no, shimmer
    as the arrows fill the barking mouth, a damaru on the guess, a hit on the thumb, a bell on the closing question."""
    c = {b: cues(tl, b) for b in CUES}
    t_end = min(c["k16"]["N"], tl["e27"].end - 0.05)
    want = [(c["k1"]["K"], "shimmer", 0), (c["k12"]["A"], "hit", 0), (t_end, "bell", 0),
            (c["k7"]["S"], "shimmer", 0), (c["k5"]["M"], "hit", 0), (c["k11"]["Q"], "damaru", 0)]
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
