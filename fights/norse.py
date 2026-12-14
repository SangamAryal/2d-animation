"""Fight 11 gear: NINJA (shinobi) vs VIKING (berserker), on a snowy fjord.

Gear notes this module follows:

SHINOBI (Sengoku-era ninja, as pop culture draws him)
  * shinobi shozoku: hood (zukin) wrapped over the head with only an eye
    slit, a jacket with crossed collar, hakama tied in at the shins with
    kyahan (shin wraps), split-toe tabi; indigo-black (real shinobi wore dark
    blue / brown; the all-black look comes from kabuki stagehands)
  * tekko: hand-and-forearm guards with small iron plates
  * straight short sword (ninjato, square tsuba) carried on the back, kunai
    in a thigh holster, smoke bombs (torinoko / metsubushi) in the sash
VIKING BERSERKER (10th c.)
  * berserkr = "bear-shirt": a bear pelt worn over the head and shoulders
    instead of a helmet (no horns: horned helmets are 19th-century opera)
  * long hair, long braided beard, wool tunic to mid-thigh with a woven trim
    band, leather belt, seax (single-edged long knife) across the belly
  * trousers with winingas (leg wraps), leather turnshoes, silver arm rings
  * round shield ~85 cm of planks, painted, iron boss in the middle,
    rawhide-bound rim, held by a grip behind the boss
  * skeggox (bearded axe): the blade's lower edge hangs down in a "beard"
    that can hook a shield rim, a leg or a blade; one-handed haft
Both are kit styles drawn through ancient.py's kit hooks.
"""
import math

import numpy as np
import skia

from draw import col, fill, line, polyline, stroke
from rig import R_HEAD
from ancient import _P, _along, _frame, _head_axes, _poly

INK = "#1a1410"
FUR = "#6b4a2e"
FUR_D = "#3e2a1a"
FUR_HI = "#8c6a48"
TUNIC = "#3d5d45"
TRIM = "#c9a24a"
SILVER = "#d8dde2"
WOOL = "#7a6a58"
NINJA_HI = "#4a557a"
SASH = "#9e1d2a"


def _perp(a, b):
    dx, dy = b[0] - a[0], b[1] - a[1]
    L = max(1e-6, math.hypot(dx, dy))
    return -dy / L, dx / L, dx / L, dy / L


# ================================================================ legs
def leg_gear(c, J, side, style, alpha=1.0, flat=None):
    kit = style.get("kit")
    S = J["size"]
    W = style.get("limb", 8.5) * S
    hip, kn, ft = J["hip"], J["kn" + side], J["ft" + side]
    if kit == "viking":
        tr = flat or (WOOL if side == "f" else "#5e5144")
        line(c, hip, kn, stroke(col(flat or INK, alpha), W + 4.0 * S))
        line(c, kn, ft, stroke(col(flat or INK, alpha), W + 3.0 * S))
        line(c, hip, kn, stroke(col(tr, alpha), W + 1.4 * S))
        # winingas: wool strips wound from the knee to the ankle
        line(c, kn, ft, stroke(col(flat or ("#a89a80" if side == "f" else "#8a7d66"), alpha), W + 0.6 * S))
        if not flat:
            nx, ny, ux, uy = _perp(kn, ft)
            for u in (0.18, 0.36, 0.54, 0.72):
                q = _along(kn, ft, u)
                line(c, (q[0] + nx * W * 0.62, q[1] + ny * W * 0.62 + 2.5 * S),
                     (q[0] - nx * W * 0.62, q[1] - ny * W * 0.62 - 2.5 * S), stroke(col("#6e624f", alpha), 1.4 * S))
        # turnshoe
        c.drawCircle(ft[0], ft[1], W * 0.62, fill(col(flat or "#3a2618", alpha)))
    elif kit == "ninja":
        # kyahan: pale grey wraps on the shin, black tabi
        if not flat:
            g0, g1 = _along(kn, ft, 0.14), _along(kn, ft, 0.9)
            line(c, g0, g1, stroke(col(NINJA_HI, alpha), W * 0.95, skia.Paint.kButt_Cap))
            nx, ny, ux, uy = _perp(kn, ft)
            for u in (0.3, 0.5, 0.7):
                q = _along(kn, ft, u)
                line(c, (q[0] + nx * W * 0.5, q[1] + ny * W * 0.5 - 2 * S),
                     (q[0] - nx * W * 0.5, q[1] - ny * W * 0.5 + 2 * S), stroke(col("#2a3150", alpha), 1.3 * S))
            c.drawCircle(ft[0], ft[1], W * 0.6, fill(col("#0e1018", alpha)))
            if side == "f":
                # kunai holster on the front thigh, ring pommel showing
                q = _along(hip, kn, 0.55)
                nx, ny, ux, uy = _perp(hip, kn)
                line(c, (q[0] + nx * W * 0.6, q[1] + ny * W * 0.6), (q[0] - nx * W * 0.6, q[1] - ny * W * 0.6),
                     stroke(col("#5a3a26", alpha), 3.0 * S, skia.Paint.kButt_Cap))
                h = (q[0] - ux * 7 * S + nx * W * 0.7, q[1] - uy * 7 * S + ny * W * 0.7)
                line(c, (q[0] + nx * W * 0.7, q[1] + ny * W * 0.7), h, stroke(col("#9aa3ad", alpha), 2.0 * S))
                c.drawCircle(h[0], h[1], 2.4 * S, stroke(col("#9aa3ad", alpha), 1.3 * S))


# ================================================================ torso
def torso_gear(c, J, style, alpha=1.0, flat=None):
    kit = style.get("kit")
    if kit == "viking":
        _viking_torso(c, J, style, alpha, flat)
    elif kit == "ninja":
        _ninja_torso(c, J, style, alpha, flat)


def _viking_torso(c, J, style, alpha, flat):
    P, L = _P(J)
    S = J["size"]
    w = 11.5 * S
    dark = flat or INK
    tun = flat or style.get("tunic", TUNIC)
    # tunic: from mid-thigh to the shoulders, flaring at the hem
    _poly(c, [P(-24 * S, -w - 6 * S), P(-24 * S, w + 6 * S), P(L - 4 * S, w), P(L - 4 * S, -w)],
          tun, dark, 2.0 * S, alpha)
    if not flat:
        # woven trim band at the hem, a slit at the front
        line(c, P(-20 * S, -w - 5 * S), P(-20 * S, w + 5 * S), stroke(col(TRIM, alpha), 3.0 * S, skia.Paint.kButt_Cap))
        line(c, P(-24 * S, w * 0.15), P(-12 * S, w * 0.15), stroke(col(INK, alpha * 0.6), 1.4 * S))
    # leather belt, bronze buckle, the seax across the belly
    _poly(c, [P(5 * S, -w - 1 * S), P(5 * S, w + 1.5 * S), P(-1 * S, w + 1.5 * S), P(-1 * S, -w - 1 * S)],
          flat or "#4a2c18", dark, 1.6 * S, alpha)
    if not flat:
        q = P(2 * S, w * 0.55)
        c.drawRect(skia.Rect(q[0] - 2.6 * S, q[1] - 2.6 * S, q[0] + 2.6 * S, q[1] + 2.6 * S),
                   fill(col(TRIM, alpha)))
        if J["p"].get("alt", 0) < 0.5:
            line(c, P(-2 * S, w + 3 * S), P(3 * S, -w - 10 * S), stroke(col(INK, alpha), 6.4 * S))
            line(c, P(-2 * S, w + 3 * S), P(3 * S, -w - 10 * S), stroke(col("#5a3a22", alpha), 4.2 * S))
            line(c, P(-3 * S, w + 3 * S), P(-5 * S, w + 12 * S), stroke(col("#2a1a10", alpha), 3.6 * S))
    # bear pelt over the shoulders, shaggy edge hanging down the back and chest
    pel = flat or FUR
    pts = [P(L + 4 * S, -w - 4 * S), P(L + 5 * S, w * 0.6), P(L - 6 * S, w + 3 * S),
           P(L - 12 * S, w * 0.7), P(L - 9 * S, w * 0.3), P(L - 15 * S, 0), P(L - 11 * S, -w * 0.3),
           P(L - 22 * S, -w - 3 * S), P(L - 18 * S, -w - 8 * S), P(L - 30 * S, -w - 9 * S),
           P(L - 24 * S, -w - 13 * S), P(L - 6 * S, -w - 12 * S)]
    _poly(c, pts, pel, dark, 2.0 * S, alpha)
    if not flat:
        for a_, b_ in ((L - 4, -w * 0.4), (L - 10, -w - 4), (L - 2, w * 0.2), (L - 18, -w - 6)):
            q0 = P(a_ * S, b_)
            q1 = P((a_ - 5) * S, b_ - 2 * S)
            line(c, q0, q1, stroke(col(FUR_D, alpha), 1.6 * S))
        # bear paws knotted at the chest
        q = P(L - 8 * S, w * 0.75)
        c.drawCircle(q[0], q[1], 3.6 * S, fill(col(FUR_D, alpha)))
        for k in (-1, 0, 1):
            cl = P(L - 11 * S, w * 0.75 + k * 2.2 * S)
            c.drawCircle(cl[0], cl[1], 0.9 * S, fill(col("#efe6cf", alpha)))


def _ninja_torso(c, J, style, alpha, flat):
    P, L = _P(J)
    S = J["size"]
    w = 8.5 * S
    if flat:
        return
    # crossed collar (the lapel runs from the back of the neck down the chest)
    line(c, P(L - 1 * S, -w * 0.5), P(L * 0.45, w * 0.95), stroke(col(NINJA_HI, alpha), 2.6 * S))
    line(c, P(L - 3 * S, w * 0.4), P(L * 0.62, w * 0.9), stroke(col(NINJA_HI, alpha * 0.8), 1.8 * S))
    # obi sash, knot tails at the back
    _poly(c, [P(9 * S, -w - 1 * S), P(9 * S, w + 1 * S), P(2 * S, w + 1 * S), P(2 * S, -w - 1 * S)],
          style.get("sash", SASH), INK, 1.4 * S, alpha)
    k = P(5 * S, -w - 1 * S)
    polyline(c, [k, P(-3 * S, -w - 6 * S)], stroke(col(style.get("sash", SASH), alpha), 3.0 * S))
    # smoke bombs: two dark balls tied at the sash
    for b in (0.15, 0.55):
        q = P(4 * S, w * b)
        c.drawCircle(q[0], q[1], 3.0 * S, fill(col("#15171f", alpha)))
        c.drawCircle(q[0] - 0.8 * S, q[1] + 0.8 * S, 0.9 * S, fill(col("#8a90a0", alpha)))


def back_sheath(c, J, style, alpha=1.0, flat=None):
    """Ninjato saya strapped across the back, mouth over the shoulder. Drawn
    behind the body; while sheathed the hilt sticks up over the shoulder."""
    P, L = _P(J)
    S = J["size"]
    w = 8.5 * S
    a = P(L + 6 * S, -w - 2 * S)      # mouth, behind the back shoulder
    b = P(-10 * S, -w - 18 * S)      # chape, low behind the hips
    line(c, a, b, stroke(col(flat or INK, alpha), 7.6 * S))
    line(c, a, b, stroke(col(flat or "#2c1a14", alpha), 5.4 * S))
    if not flat:
        line(c, _along(a, b, 0.3), _along(a, b, 0.32), stroke(col(SASH, alpha), 6.0 * S, skia.Paint.kButt_Cap))
    if J["p"].get("sheath", 0) > 0.5:
        dx, dy = a[0] - b[0], a[1] - b[1]
        Ln = max(1e-6, math.hypot(dx, dy))
        ux, uy = dx / Ln, dy / Ln
        h = (a[0] + ux * 19 * S, a[1] + uy * 19 * S)
        nx, ny = -uy, ux
        g = 5.5 * S
        c.drawRect(skia.Rect(a[0] - g, a[1] - g, a[0] + g, a[1] + g), fill(col(flat or "#111111", alpha)))
        line(c, a, h, stroke(col(flat or "#111111", alpha), 5.0 * S, skia.Paint.kButt_Cap))
        if not flat:
            for u in (0.3, 0.6, 0.9):
                q = _along(a, h, u)
                line(c, (q[0] + nx * 2.2 * S, q[1] + ny * 2.2 * S), (q[0] - nx * 2.2 * S, q[1] - ny * 2.2 * S),
                     stroke(col("#c8ccd4", alpha), 1.1 * S))


# ================================================================ heads
def head_gear(c, J, style, alpha=1.0, flat=None):
    kit = style.get("kit")
    hx, hy = J["head"]
    S = J["size"]
    R = R_HEAD * S * style.get("head", 1.0)
    ux, uy, rx, ry = _head_axes(J)

    def P(a, b):  # a forward, b up, in head radii
        return (hx + rx * a * R + ux * b * R, hy + ry * a * R + uy * b * R)
    if kit == "viking":
        _viking_head(c, P, R, S, style, alpha, flat)
    elif kit == "ninja":
        _ninja_head(c, P, R, S, style, alpha, flat)


def _path(pts, quads=()):
    p = skia.Path()
    p.moveTo(*pts[0])
    for q in pts[1:]:
        p.lineTo(*q)
    p.close()
    return p


def _viking_head(c, P, R, S, style, alpha, flat):
    hair = flat or style.get("hair", "#c9782e")
    # long hair down the back of the neck
    p = skia.Path()
    p.moveTo(*P(-0.3, 0.6))
    p.quadTo(*P(-1.35, 0.2), *P(-1.25, -1.35))
    p.lineTo(*P(-0.75, -1.15))
    p.quadTo(*P(-0.75, -0.3), *P(-0.2, -0.1))
    p.close()
    c.drawPath(p, fill(col(hair, alpha)))
    if not flat:
        c.drawPath(p, stroke(col(INK, alpha), 1.6 * S))
        # eye under a heavy brow
        e = P(0.6, 0.12)
        c.drawCircle(e[0], e[1], 1.6 * S, fill(col(INK, alpha)))
        line(c, P(0.35, 0.36), P(0.92, 0.28), stroke(col(hair, alpha), 2.6 * S))
        n0, n1 = P(0.95, 0.15), P(1.18, -0.12)
        line(c, n0, n1, stroke(col(style["body"], alpha), 3.0 * S))
    # big beard from the jaw, in two braids with metal rings
    bp = skia.Path()
    bp.moveTo(*P(-0.45, -0.1))
    bp.quadTo(*P(0.2, -0.05), *P(1.02, -0.25))
    bp.quadTo(*P(1.1, -0.9), *P(0.75, -1.35))
    bp.lineTo(*P(0.55, -2.15))
    bp.lineTo(*P(0.3, -1.35))
    bp.quadTo(*P(-0.2, -1.0), *P(-0.45, -0.1))
    bp.close()
    c.drawPath(bp, fill(col(hair, alpha)))
    if not flat:
        c.drawPath(bp, stroke(col(INK, alpha), 1.6 * S))
        line(c, P(0.42, -0.6), P(0.5, -1.4), stroke(col("#9a5420", alpha), 1.2 * S))
        for b_ in (-1.55, -1.8):
            line(c, P(0.4, b_), P(0.68, b_ - 0.04), stroke(col(SILVER, alpha), 2.0 * S, skia.Paint.kButt_Cap))
        # mouth line in the moustache
        line(c, P(0.7, -0.38), P(1.0, -0.36), stroke(col(INK, alpha * 0.8), 1.2 * S))
    # bear-head hood: skull over the crown, ear, snout over the brow
    fur = flat or FUR
    hp = skia.Path()
    hp.moveTo(*P(1.0, 0.36))
    hp.quadTo(*P(1.55, 0.42), *P(1.78, 0.62))      # long bear snout over the brow
    hp.quadTo(*P(1.85, 0.95), *P(1.3, 1.05))
    hp.quadTo(*P(1.0, 1.4), *P(0.4, 1.38))
    hp.quadTo(*P(-0.6, 1.5), *P(-1.15, 0.65))
    hp.quadTo(*P(-1.45, -0.1), *P(-1.35, -0.9))      # pelt down the back of the neck
    hp.lineTo(*P(-1.0, -0.7))
    hp.quadTo(*P(-1.0, 0.2), *P(-0.55, 0.55))
    hp.quadTo(*P(0.2, 0.75), *P(1.05, 0.38))
    hp.close()
    c.drawPath(hp, fill(col(fur, alpha)))
    if not flat:
        c.drawPath(hp, stroke(col(INK, alpha), 1.8 * S))
        # ear
        ep = P(-0.35, 1.45)
        c.drawCircle(ep[0], ep[1], 0.28 * R, fill(col(FUR, alpha)))
        c.drawCircle(ep[0], ep[1], 0.28 * R, stroke(col(INK, alpha), 1.4 * S))
        c.drawCircle(ep[0], ep[1], 0.13 * R, fill(col(FUR_D, alpha)))
        # nose + glassy eye of the bear, teeth over the forehead
        ns = P(1.76, 0.82)
        c.drawCircle(ns[0], ns[1], 0.13 * R, fill(col("#1a1210", alpha)))
        be = P(1.05, 1.12)
        c.drawCircle(be[0], be[1], 0.08 * R, fill(col("#1a1210", alpha)))
        for a_ in (0.95, 1.2, 1.45):
            t0 = P(a_, 0.46 + (a_ - 0.95) * 0.1)
            t1 = P(a_ - 0.03, 0.27 + (a_ - 0.95) * 0.1)
            line(c, t0, t1, stroke(col("#efe6cf", alpha), 1.4 * S))
        line(c, P(-0.2, 1.2), P(-0.6, 0.9), stroke(col(FUR_HI, alpha), 1.2 * S))


def _ninja_head(c, P, R, S, style, alpha, flat):
    if flat:
        return
    # eye slit: a band of skin across the front of the hood
    skin = style.get("skin", "#d9a77c")
    p = skia.Path()
    p.moveTo(*P(0.05, 0.36))
    p.quadTo(*P(0.75, 0.42), *P(1.0, 0.3))
    p.quadTo(*P(1.04, 0.12), *P(0.98, -0.02))
    p.quadTo(*P(0.65, -0.06), *P(0.05, 0.02))
    p.close()
    c.drawPath(p, fill(col(skin, alpha)))
    # fierce eye: white with a dark pupil, angry brow line of the hood
    e = P(0.62, 0.16)
    c.drawCircle(e[0], e[1], 2.4 * S, fill(col("#ffffff", alpha)))
    pe = P(0.7, 0.15)
    c.drawCircle(pe[0], pe[1], 1.3 * S, fill(col("#0c0c10", alpha)))
    line(c, P(0.3, 0.42), P(0.95, 0.3), stroke(col(style["body"], alpha), 2.4 * S))
    # hood folds and the knot at the back of the head
    line(c, P(-0.2, 0.95), P(-0.45, -0.75), stroke(col(NINJA_HI, alpha * 0.8), 1.3 * S))
    k = P(-0.98, 0.2)
    c.drawCircle(k[0], k[1], 3.2 * S, fill(col(style.get("band", SASH), alpha)))


# ================================================================ arms
def arm_gear(c, J, style, alpha=1.0, flat=None):
    kit = style.get("kit")
    S = J["size"]
    W = style.get("limb", 8.5) * S
    sho, elf, haf = J["sho"], J["elf"], J["haf"]
    if kit == "viking" and not flat:
        # tunic sleeve to the elbow, silver arm rings, a leather bracer
        line(c, sho, _along(sho, elf, 0.55), stroke(col(INK, alpha), W + 3.6 * S, skia.Paint.kButt_Cap))
        line(c, sho, _along(sho, elf, 0.55), stroke(col(style.get("tunic", TUNIC), alpha), W + 1.4 * S, skia.Paint.kButt_Cap))
        for u in (0.3, 0.42):
            a = _along(elf, haf, u)
            nx, ny, _, _ = _perp(elf, haf)
            line(c, (a[0] + nx * W * 0.62, a[1] + ny * W * 0.62), (a[0] - nx * W * 0.62, a[1] - ny * W * 0.62),
                 stroke(col(SILVER, alpha), 2.4 * S, skia.Paint.kButt_Cap))
        line(c, _along(elf, haf, 0.62), _along(elf, haf, 0.9), stroke(col("#4a2c18", alpha), W + 1.2 * S, skia.Paint.kButt_Cap))
    elif kit == "ninja" and not flat:
        # tekko: plated guard over the back of the forearm and hand
        line(c, _along(elf, haf, 0.3), haf, stroke(col("#3a3f4c", alpha), W * 0.9, skia.Paint.kButt_Cap))
        for u in (0.45, 0.65, 0.85):
            q = _along(elf, haf, u)
            c.drawCircle(q[0], q[1], 1.5 * S, fill(col("#9aa3ad", alpha)))


def back_arm_gear(c, J, style, alpha=1.0, flat=None):
    if style.get("kit") == "viking" and not flat:
        S = J["size"]
        W = style.get("limb", 8.5) * S
        sho, elb = J["sho"], J["elb"]
        line(c, sho, _along(sho, elb, 0.55), stroke(col(INK, alpha), W + 3.6 * S, skia.Paint.kButt_Cap))
        line(c, sho, _along(sho, elb, 0.55), stroke(col("#2f4836", alpha), W + 1.4 * S, skia.Paint.kButt_Cap))


# ================================================================ shield
def draw_round(c, R, S, style, alpha=1.0):
    """Viking round shield face, centred at the origin (caller transforms)."""
    a, b = style.get("paint", ("#b3262e", "#efe3c8"))
    n = 8
    for i in range(n):
        p = skia.Path()
        p.moveTo(0, 0)
        p.arcTo(skia.Rect(-R, -R, R, R), i * 360 / n - 90 + 12, 360 / n, False)
        p.close()
        c.drawPath(p, fill(col(a if i % 2 == 0 else b, alpha)))
    # plank seams
    for k in (-0.55, -0.2, 0.15, 0.5):
        x = k * R
        h = math.sqrt(max(0.0, R * R - x * x))
        c.drawLine(x, -h, x, h, stroke(col("#000000", alpha * 0.18), 1.2 * S))
    # rawhide-bound rim, iron boss with rivets
    c.drawCircle(0, 0, R - 1.6 * S, stroke(col("#7a5534", alpha), 3.4 * S))
    c.drawCircle(0, 0, R, stroke(col(INK, alpha), 2.4 * S))
    boss = skia.Paint(AntiAlias=True)
    boss.setShader(skia.GradientShader.MakeRadial(
        (-R * 0.06, R * 0.07), R * 0.3,
        [col("#c9ced4", alpha).toColor(), col("#6e747c", alpha).toColor(), col("#33373d", alpha).toColor()],
        [0.0, 0.6, 1.0]))
    c.drawCircle(0, 0, R * 0.24, boss)
    c.drawCircle(0, 0, R * 0.24, stroke(col(INK, alpha), 1.8 * S))
    for i in range(6):
        t = i * math.pi / 3
        c.drawCircle(math.cos(t) * R * 0.3, math.sin(t) * R * 0.3, 1.1 * S, fill(col("#3b3f45", alpha)))
    # nicks left by earlier fights
    for t, rr in ((0.6, 0.9), (2.3, 0.94), (4.1, 0.88)):
        c.drawLine(math.cos(t) * R * rr, math.sin(t) * R * rr, math.cos(t) * R, math.sin(t) * R,
                   stroke(col(INK, alpha * 0.6), 1.4 * S))


# ================================================================ weapons
def draw_bearded_axe(c, J, style, alpha=1.0, flat=None):
    """Skeggox: one-handed haft, the blade's lower edge hangs down along the
    haft in a hooked beard, a short poll behind the eye."""
    S = J["size"]
    butt, tip = J["hilt0"], J["tip"]
    dark = flat or "#171310"
    if J["p"].get("haft", 0) > 0.5:      # the head was cut off: a splintered stick
        end = _along(butt, tip, 0.55)
        line(c, butt, end, stroke(col(dark, alpha), 6.6 * S))
        line(c, butt, end, stroke(col(flat or style.get("wood", "#6e4a2a"), alpha), 3.8 * S))
        sx, sy = J["sw_dir"]
        for k, (a, b) in enumerate(((0, 6), (-3, 4), (3, 3))):
            q = (end[0] + sx * b * S - sy * a * S, end[1] + sy * b * S + sx * a * S)
            line(c, end, q, stroke(col(flat or "#e8cfa0", alpha), 1.6 * S))
        line(c, butt, _along(butt, tip, 0.22), stroke(col(flat or "#3a2414", alpha), 5.2 * S))
        return
    line(c, butt, tip, stroke(col(dark, alpha), 6.6 * S))
    line(c, butt, tip, stroke(col(flat or style.get("wood", "#6e4a2a"), alpha), 3.8 * S))
    sx, sy = J["sw_dir"]
    f = J["facing"]
    _axe_head(c, tip, (sx, sy), f, S, style, alpha, flat)
    # leather grip near the butt
    line(c, butt, _along(butt, tip, 0.22), stroke(col(flat or "#3a2414", alpha), 5.2 * S))


def _axe_head(c, tip, sdir, f, S, style, alpha=1.0, flat=None):
    dark = flat or "#171310"
    sx, sy = sdir
    nx, ny = sy * f, -sx * f            # the edge leads the swing

    def Q(a, n):    # a down the haft from the head's top, n toward the edge
        return (tip[0] - sx * a * S + nx * n * S, tip[1] - sy * a * S + ny * n * S)
    path = skia.Path()
    path.moveTo(*Q(-2, -5))
    path.lineTo(*Q(-2, 4))
    path.quadTo(*Q(-4, 13), *Q(-7, 22))           # upper horn of the edge
    path.quadTo(*Q(10, 28), *Q(34, 24))           # the cutting edge, long beard
    path.lineTo(*Q(40, 18))                       # beard tip, hooked toward the hand
    path.quadTo(*Q(30, 8), *Q(9, 4))              # deep inside curve of the beard
    path.lineTo(*Q(9, -5))
    path.close()
    c.drawPath(path, fill(col(flat or style.get("steel", "#c9ced4"), alpha)))
    c.drawPath(path, stroke(col(dark, alpha), 2.2 * S))
    if not flat:
        edge = skia.Path()
        edge.moveTo(*Q(-7, 22))
        edge.quadTo(*Q(10, 28), *Q(34, 24))
        c.drawPath(edge, stroke(col("#ffffff", alpha), 1.8 * S))
        # dark eye socket, a ring of wire under the head
        c.drawCircle(*Q(4, 0), 2.2 * S, fill(col("#3b3f45", alpha)))
        for a in (14, 17):
            q = Q(a, 0)
            c.drawCircle(q[0], q[1], 3.2 * S, fill(col(style.get("wrap", "#2c2522"), alpha)))


def draw_ninjato(c, J, style, alpha=1.0, flat=None, broken=0.0):
    """Straight single-edged short sword, square black tsuba, wrapped hilt."""
    S = J["size"]
    sx, sy = J["sw_dir"]
    hilt0, guard, tip = J["hilt0"], J["guard"], J["tip"]
    if broken > 0.5:
        tip = (guard[0] + sx * 30 * S, guard[1] + sy * 30 * S)
    f = J["facing"]
    nx, ny = -sy * f, sx * f
    dark = flat or "#111111"
    w = 2.6 * S
    p = skia.Path()
    p.moveTo(guard[0] + nx * w, guard[1] + ny * w)
    p.lineTo(tip[0] - sx * 6 * S + nx * w, tip[1] - sy * 6 * S + ny * w)
    p.lineTo(*tip)
    p.lineTo(tip[0] - sx * 4 * S - nx * w, tip[1] - sy * 4 * S - ny * w)
    p.lineTo(guard[0] - nx * w, guard[1] - ny * w)
    p.close()
    c.drawPath(p, fill(col(flat or style.get("steel", "#e9eef2"), alpha)))
    c.drawPath(p, stroke(col(dark, alpha), 1.8 * S))
    if not flat:
        line(c, (guard[0] - nx * w * 0.2, guard[1] - ny * w * 0.2),
             (tip[0] - sx * 8 * S - nx * w * 0.2, tip[1] - sy * 8 * S - ny * w * 0.2),
             stroke(col("#9aa6b0", alpha), 1.0 * S))
    line(c, hilt0, guard, stroke(col(dark, alpha), 5.4 * S, skia.Paint.kButt_Cap))
    if not flat:
        for u in (0.25, 0.5, 0.75):
            q = _along(hilt0, guard, u)
            line(c, (q[0] + nx * 2.2 * S, q[1] + ny * 2.2 * S), (q[0] - nx * 2.2 * S, q[1] - ny * 2.2 * S),
                 stroke(col("#c8ccd4", alpha), 1.0 * S))
    g = 5.8 * S
    c.save()
    c.translate(*guard)
    c.rotate(math.degrees(math.atan2(sy, sx)))
    c.drawRect(skia.Rect(-1.8 * S, -g, 1.8 * S, g), fill(col(dark, alpha)))
    c.restore()


def draw_kunai(c, p0, ux, uy, S, alpha=1.0, flat=None, L=30):
    """Kunai lying from p0 (ring end) along (ux, uy)."""
    nx, ny = -uy, ux
    tip = (p0[0] + ux * L * S, p0[1] + uy * L * S)
    hb = (p0[0] + ux * 10 * S, p0[1] + uy * 10 * S)
    p = skia.Path()
    p.moveTo(*hb)
    p.lineTo(hb[0] + ux * 4 * S + nx * 3.4 * S, hb[1] + uy * 4 * S + ny * 3.4 * S)
    p.lineTo(*tip)
    p.lineTo(hb[0] + ux * 4 * S - nx * 3.4 * S, hb[1] + uy * 4 * S - ny * 3.4 * S)
    p.close()
    c.drawPath(p, fill(col(flat or "#c3cad2", alpha)))
    c.drawPath(p, stroke(col(flat or INK, alpha), 1.4 * S))
    line(c, p0, hb, stroke(col(flat or "#2a2a30", alpha), 3.2 * S))
    c.drawCircle(p0[0] - ux * 2.4 * S, p0[1] - uy * 2.4 * S, 2.6 * S, stroke(col(flat or "#7d858f", alpha), 1.4 * S))


# ================================================================ scene
SNOW = "#eef3f7"


def background_fjord(R, c, cx, z, dark):
    """Winter fjord at dusk: cold sky, snowy peaks, dark water, pines, a
    longhouse on the shore, and a snowy beach to fight on."""
    W, H, gy, s = R.W, R.H, R.gy, R.s
    sky = skia.Paint()
    sky.setShader(skia.GradientShader.MakeLinear(
        [(0, 0), (0, gy)], [col("#5d7590").toColor(), col("#c9cfd6").toColor(), col("#f0d2b4").toColor()],
        [0.0, 0.62, 1.0]))
    c.drawRect(skia.Rect(0, 0, W, gy), sky)
    # low sun behind the peaks
    sxp = W * 0.3 - cx * 0.03 * s
    c.drawCircle(sxp, gy - 0.29 * H, 0.2 * W, fill(col("#ffe2c0", 0.25)))
    c.drawCircle(sxp, gy - 0.29 * H, 0.06 * W, fill(col("#fff1de", 0.9)))

    def ridge(par, base, amp, seed, f1=0.0021, f2=0.0047):
        pts = []
        for i in range(0, W + 24, 12):
            wx = (i - W / 2) / s + cx * par * z / s * 0.5 + seed
            h = base + amp * (0.5 * abs(math.sin(wx * f1)) + 0.3 * abs(math.sin(wx * f2 + 1.3))
                              + 0.12 * abs(math.sin(wx * 0.017 + 0.4)) + 0.04 * math.sin(wx * 0.05))
            pts.append((i, gy - h * s))
        return pts

    def fillr(pts, color, yb):
        p = skia.Path()
        p.moveTo(0, yb)
        for q in pts:
            p.lineTo(*q)
        p.lineTo(W, yb)
        p.close()
        c.drawPath(p, fill(col(color)))
        return p
    water_y = gy - 0.075 * H
    # far peaks, snow caps
    far = ridge(0.03, 300, 380, 700, 0.0024, 0.0061)
    fp = fillr(far, "#8394a8", water_y)
    top = min(q[1] for q in far)
    yth = top + 0.42 * (water_y - top)
    c.save()
    c.clipPath(fp)
    snow = skia.Path()
    snow.moveTo(*far[0])
    for q in far:
        snow.lineTo(*q)
    for k, q in enumerate(reversed(far)):
        u = max(0.0, (yth - q[1]) / max(1.0, yth - top))
        snow.lineTo(q[0], q[1] + (95 * u ** 0.8 + 14 * math.sin(k * 1.7) * u) * s)
    snow.close()
    c.drawPath(snow, fill(col("#f3f6fa")))
    c.restore()
    c.drawPath(fp, stroke(col("#6f8196", 0.6), 2 * s))
    # nearer cliffs of the fjord, darker, with snow streaks
    near = ridge(0.07, 110, 200, 3100, 0.0031, 0.0083)
    npth = fillr(near, "#4d5b6c", water_y)
    c.save()
    c.clipPath(npth)
    rng = np.random.default_rng(3)
    for k in range(26):
        x = (rng.uniform(0, W * 1.5) - cx * 0.07 * s * z) % (W * 1.5) - W * 0.25
        y = rng.uniform(gy - 0.42 * H, water_y)
        c.drawLine(x, y, x + rng.uniform(10, 40) * s, y + rng.uniform(20, 70) * s,
                   stroke(col("#dfe6ee", 0.55), rng.uniform(2, 5) * s))
    c.restore()
    # fjord water with the low sun's glint
    wp = skia.Paint()
    wp.setShader(skia.GradientShader.MakeLinear(
        [(0, water_y), (0, gy)], [col("#3d5167").toColor(), col("#6f8499").toColor()]))
    c.drawRect(skia.Rect(0, water_y, W, gy), wp)
    for k in range(9):
        y = water_y + (k + 0.5) * (gy - water_y) / 9
        x = sxp + math.sin(k * 2.1) * 30 * s
        c.drawLine(x - (14 + k * 4) * s, y, x + (14 + k * 4) * s, y, stroke(col("#ffe7c9", 0.5), 2 * s))
    # far shore: pines and a longhouse (parallax 0.35)
    par = 0.35
    shore = gy - 0.012 * H

    def sx(wx):
        return W / 2 + (wx - cx) * z * par
    rng = np.random.default_rng(9)
    pine_xs = sorted(rng.uniform(-2400, 2400, 70))
    for wx in pine_xs:
        x = sx(wx)
        if x < -60 * s or x > W + 60 * s:
            continue
        h = rng.uniform(0.045, 0.085) * H
        wv = h * 0.34
        p = skia.Path()
        p.moveTo(x, shore - h)
        p.lineTo(x + wv, shore)
        p.lineTo(x - wv, shore)
        p.close()
        c.drawPath(p, fill(col("#2a3a35")))
        p2 = skia.Path()     # snow on the boughs
        p2.moveTo(x, shore - h)
        p2.lineTo(x + wv * 0.35, shore - h * 0.62)
        p2.lineTo(x - wv * 0.35, shore - h * 0.62)
        p2.close()
        c.drawPath(p2, fill(col("#e9eff4", 0.85)))
    # longhouse: turf roof bowed like an upturned boat, carved gable ends
    lx = sx(380)
    lw, lh = 0.36 * W, 0.075 * H
    if -lw < lx < W + lw:
        body = skia.Rect(lx - lw / 2, shore - lh * 0.55, lx + lw / 2, shore)
        c.drawRect(body, fill(col("#5a3e2a")))
        for k in range(1, 12):
            xx = body.left() + k * lw / 12
            c.drawLine(xx, body.top(), xx, shore, stroke(col("#3e2a1c"), 1.6 * s))
        roof = skia.Path()
        roof.moveTo(lx - lw * 0.58, shore - lh * 0.5)
        roof.quadTo(lx, shore - lh * 1.35, lx + lw * 0.58, shore - lh * 0.5)
        roof.close()
        c.drawPath(roof, fill(col("#e8eef3")))
        c.drawPath(roof, stroke(col("#7c8a95"), 1.6 * s))
        for side in (-1, 1):     # crossed gable horns (dragon heads)
            gx = lx + side * lw * 0.5
            c.drawLine(gx, shore - lh * 0.55, gx + side * 10 * s, shore - lh * 1.0, stroke(col("#3e2a1c"), 3 * s))
            c.drawLine(gx + side * 10 * s, shore - lh * 1.0, gx + side * 16 * s, shore - lh * 0.94,
                       stroke(col("#3e2a1c"), 3 * s))
        c.drawRect(skia.Rect(lx - 0.012 * W, shore - lh * 0.4, lx + 0.012 * W, shore), fill(col("#20140c")))
        # smoke from the roof hole
        for k in range(5):
            c.drawCircle(lx + (k * 6 + math.sin(k) * 4) * s, shore - lh * (1.05 + 0.25 * k),
                         (6 + 3 * k) * s, fill(col("#e4e8ec", 0.35 - 0.05 * k)))
    # snowy beach to fight on
    fl = skia.Paint()
    fl.setShader(skia.GradientShader.MakeLinear(
        [(0, gy), (0, H)], [col("#f4f7fa").toColor(), col("#cdd7e1").toColor()]))
    c.drawRect(skia.Rect(0, gy - 0.004 * H, W, H), fl)
    lp = stroke(col("#aebdcc", 0.45), 2 * s)
    step = 140
    k0 = int((cx - W / z) // step) - 2
    for k in range(k0, k0 + int(2 * W / z / step) + 6):
        x = W / 2 + (k * step - cx) * z
        c.drawLine(x, gy, W / 2 + (x - W / 2) * 3.2, H, lp)
    for j in range(1, 6):
        yy = gy + (H - gy) * (j / 6) ** 1.6
        c.drawLine(0, yy, W, yy, stroke(col("#aebdcc", 0.3), 1.5 * s))
    # rocks and dead grass poking out of the snow (world-locked)
    k0 = int((cx - W / z) // 41) - 2
    for k in range(k0, k0 + int(2 * W / z / 41) + 4):
        wx = k * 41 + 15 * math.sin(k * 3.1)
        x = W / 2 + (wx - cx) * z
        if k % 3 == 0:
            r = (4 + 3 * abs(math.sin(k * 1.3))) * z
            c.drawOval(skia.Rect(x - r * 1.4, gy - r * 0.6, x + r * 1.4, gy + r * 0.5), fill(col("#7d848c")))
            c.drawOval(skia.Rect(x - r * 1.2, gy - r * 0.7, x + r * 1.1, gy - r * 0.2), fill(col("#f4f7fa")))
        else:
            hgt = (6 + 4 * abs(math.sin(k * 1.9))) * z
            for dd in (-1, 0, 1):
                c.drawLine(x, gy, x + dd * 3 * z, gy - hgt * (1 - 0.25 * abs(dd)), stroke(col("#9c8a64"), 1.8 * s))
    c.drawLine(0, gy, W, gy, stroke(col("#9aabbd"), 3.0 * s))
    snowfall(R, c, cx, z, 0.35, 0.55, 140, 1)
    if dark > 0:
        c.drawRect(skia.Rect(0, 0, W, H), fill(col("#0b1018", dark)))


def snowfall(R, c, cx, z, par, alpha, n, seed):
    """Slow flakes drifting down (screen space, parallax par)."""
    W, H, s = R.W, R.H, R.s
    t = getattr(R, "_vt", 0.0)
    rng = np.random.default_rng(seed)
    x0 = rng.uniform(0, 1, n)
    y0 = rng.uniform(0, 1, n)
    sp = rng.uniform(0.04, 0.09, n)
    r = rng.uniform(1.4, 3.2, n) * s * (1 + par)
    ph = rng.uniform(0, 6.28, n)
    for k in range(n):
        y = ((y0[k] + t * sp[k]) % 1.0) * H * 1.05 - 10 * s
        x = ((x0[k] * W * 1.3 - cx * z * par * 0.3 + math.sin(t * 0.9 + ph[k]) * 14 * s) % (W * 1.3)) - W * 0.15
        c.drawCircle(x, y, r[k], fill(col("#ffffff", alpha)))


# ---------------------------------------------------------------- the palisade
def draw_world(R, c, t, flat):
    """World-space scenery behind the fighters: the timber palisade the ninja
    runs up (its face at x = wall), drawn inside the camera transform."""
    sc = getattr(R.f, "scene", None) or {}
    if sc.get("tower"):
        draw_tower(c, sc["tower"], flat)
    if sc.get("hut"):
        draw_hut(c, sc["hut"], flat)
    if sc.get("bank") and t >= sc["bank"].get("front_until", 1e9):
        draw_bank(c, sc["bank"], flat, t)
    wall = sc.get("wall")
    if wall is None:
        return
    Hh = R.f.scene.get("wall_h", 250)
    side = R.f.scene.get("wall_side", -1)     # the wall body lies on this side of its face
    x0 = wall
    x1 = wall + side * 150
    lo, hi = min(x0, x1), max(x0, x1)
    if flat:
        c.drawRect(skia.Rect(lo, 0, hi, Hh), fill(col(flat, 0.0)))
        return
    # logs, sharpened tops, a walkway rail behind, lashings
    n = 6
    wlog = (hi - lo) / n
    for k in range(n):
        a = lo + k * wlog
        h = Hh - 8 * ((k * 7) % 3)
        p = skia.Path()
        p.moveTo(a, 0)
        p.lineTo(a, h)
        p.lineTo(a + wlog / 2, h + 18)
        p.lineTo(a + wlog, h)
        p.lineTo(a + wlog, 0)
        p.close()
        c.drawPath(p, fill(col("#6e4a2e" if k % 2 else "#7b5435")))
        c.drawPath(p, stroke(col(INK), 2.0))
        c.drawLine(a + wlog * 0.3, 10, a + wlog * 0.35, h - 10, stroke(col("#4f3420", 0.6), 1.4))
        # snow cap on the point
        q = skia.Path()
        q.moveTo(a + wlog * 0.18, h + 6)
        q.lineTo(a + wlog / 2, h + 18)
        q.lineTo(a + wlog * 0.82, h + 6)
        q.close()
        c.drawPath(q, fill(col("#f4f7fa")))
    for yy in (Hh * 0.28, Hh * 0.72):
        c.drawRect(skia.Rect(lo - 2, yy - 3, hi + 2, yy + 3), fill(col("#4a3020")))
    # snow drift at the foot, a shield hung on the wall
    dr = skia.Path()
    dr.moveTo(lo - 30, 0)
    dr.quadTo((lo + hi) / 2, 26, hi + 30, 0)
    dr.close()
    c.drawPath(dr, fill(col("#f4f7fa")))
    c.save()
    c.translate((lo + hi) / 2, Hh * 0.52)
    c.scale(1, -1)
    draw_round(c, 26, 0.8, dict(paint=("#e0b33a", "#202020")), 1.0)
    c.restore()


# ================================================================ effects
# events (fight dict):
#   kunai  who, tf, at= shield|torso|thigh|arm|wall|ground|deflect, on=, u=, off=(a, b),
#          hand=haf|hab, src=(x, y) (thrown from inside the smoke), until= (pulled out),
#          bounce=(vx, vy) for deflect
#   smoke  x, y, r, dur, n           a smoke-bomb cloud (drawn in front of the fighters)
#   wallhit by=                      the axe bites the palisade: gash + splinters
#   rage   who=                      berserk: red eye glow, steaming breath
G_K = 900.0


def _seg_frame(J, part):
    return {"torso": ("hip", "neck"), "thigh": ("hip", "knf"), "arm": ("sho", "elf"),
            "thighb": ("hip", "knb"), "armb": ("sho", "elb")}[part]


def _along_t(a, b, u):
    return (a[0] + (b[0] - a[0]) * u, a[1] + (b[1] - a[1]) * u)


class Kunai:
    def __init__(self, R, t0, kw, seed):
        from render import video_time
        f = R.f
        self._f = f
        self.kw = kw
        self.t0, self.tf = t0, kw["tf"]
        self.at = kw.get("at", "torso")
        self.on = kw.get("on") or (f.other(kw["who"]) if kw.get("who") else None)
        self.until = kw.get("until", 1e9)
        self.S = 0.94
        if kw.get("src") is not None:
            self.p0 = kw["src"]
        else:
            J = f.joints(kw["who"], t0)
            self.p0 = J[kw.get("hand", "hab")]
        self.p1, self.attach = self._target(f)
        dx, dy = self.p1[0] - self.p0[0], self.p1[1] - self.p0[1]
        L = max(1e-6, math.hypot(dx, dy))
        self.dir = (dx / L, dy / L)
        self.rng = np.random.default_rng(seed)
        self.vt_hit = video_time(R.frames, self.tf)
        # after a deflect or a pull-out: a short ballistic fall to the snow
        self.fall = None
        if self.at == "deflect":
            vx, vy = kw.get("bounce", (-self.dir[0] * 120, 260))
            self.fall = (self.tf, self.p1, vx, vy)
        elif self.until < 1e8:
            p, d = self.pose(self.until - 1e-4)
            self.fall = (self.until, p, kw.get("toss", (90, 180))[0], kw.get("toss", (90, 180))[1])

    def _target(self, f):
        kw, at = self.kw, self.at
        if at == "wall":
            return kw["pt"], ("world", kw["pt"])
        if at == "ground":
            return (kw["x"], 2.0), ("world", (kw["x"], 2.0))
        if at == "deflect" and kw.get("pt") is not None:
            return kw["pt"], None
        J = f.joints(self.on, self.tf)
        if at in ("shield", "deflect"):
            import ancient
            (cx, cy), r = ancient.aspis_frame(J)
            a, b = kw.get("off", (0.3, 0.2))
            p = (cx + a * r * J["facing"], cy + b * r)
            return p, ("shield", (a, b), J["facing"])
        a_, b_ = _seg_frame(J, at)
        p = _along_t(J[a_], J[b_], kw.get("u", 0.6))
        return p, ("seg", (a_, b_, kw.get("u", 0.6)), J["facing"])

    def _anchor(self, f, t):
        kind = self.attach[0]
        if kind == "world":
            return self.attach[1], 1.0
        J = f.joints(self.on, t)
        if kind == "shield":
            import ancient
            (cx, cy), r = ancient.aspis_frame(J)
            a, b = self.attach[1]
            return (cx + a * r * J["facing"], cy + b * r), J["facing"] * self.attach[2]
        a_, b_, u = self.attach[1]
        return _along_t(J[a_], J[b_], u), J["facing"] * self.attach[2]

    def pose(self, t):
        """(ring-end point, direction) of the kunai at story time t, or None."""
        f = self._f
        if t < self.t0:
            return None
        if t < self.tf:
            u = (t - self.t0) / max(1e-6, self.tf - self.t0)
            sag = 18 * 4 * u * (1 - u)
            p = (self.p0[0] + (self.p1[0] - self.p0[0]) * u, self.p0[1] + (self.p1[1] - self.p0[1]) * u - sag)
            tip = (p[0] - self.dir[0] * 26 * self.S, p[1] - self.dir[1] * 26 * self.S)
            return tip, self.dir
        if self.fall and t >= self.fall[0]:
            t1, p, vx, vy = self.fall
            s = t - t1
            T_land = (vy + math.sqrt(vy * vy + 2 * G_K * max(0.0, p[1] - 3))) / G_K
            s = min(s, T_land)
            q = (p[0] + vx * s, max(3.0, p[1] + vy * s - 0.5 * G_K * s * s))
            spin = math.radians(900 * s) if s < T_land else math.radians(900 * T_land)
            if s >= T_land:
                return (q[0] - 12 * self.S, 3.0), (1.0, -0.05)
            ux, uy = math.cos(spin), math.sin(spin)
            return (q[0] - ux * 12 * self.S, q[1] - uy * 12 * self.S), (ux, uy)
        if self.attach is None:
            return None
        anc, fs = self._anchor(f, t)
        d = (self.dir[0] * fs, self.dir[1]) if self.attach[0] != "world" else self.dir
        bury = 9 * self.S
        L = 30 * self.S
        return (anc[0] - d[0] * (L - bury), anc[1] - d[1] * (L - bury)), d


def prepare(R):
    from render import video_time
    f = R.f
    R.kunais, R.smokes, R.wallhits, R.rage = [], [], [], {}
    for t, k, kw in f.ev:
        vt = video_time(R.frames, t)
        seed = 9000 + len(R.kunais) * 7 + int(t * 100)
        if k == "kunai":
            ku = Kunai(R, t, kw, seed)
            R.kunais.append(ku)
            R.cues.append((vt, "kunaithrow", dict(v=kw.get("v", 0.9))))
            vh = ku.vt_hit
            if ku.at in ("shield", "wall"):
                R.cues.append((vh, "kunaithunk", dict(v=1.0)))
                R.fx.append((vh, "clash", dict(pt=ku.p1, seed=seed, v=0.45)))
            elif ku.at == "deflect":
                R.cues.append((vh, "kunaiclink", dict(v=1.0)))
                R.fx.append((vh, "clash", dict(pt=ku.p1, seed=seed, v=0.6)))
            elif ku.at == "ground":
                R.cues.append((vh, "kunaidrop", dict(v=1.0)))
            else:
                R.cues.append((vh, "kunaiflesh", dict(v=1.0)))
                B = f.joints(ku.on, ku.tf)
                dirx = 1.0 if ku.dir[0] > 0 else -1.0
                lim = ku.attach[1] if ku.at != "torso" else None
                R.add_wound(vh, ku.on, B, ku.p1, seed, lim)
                R.blood.append((vh, ku.p1, dirx, kw.get("blood", 8), seed))
            if ku.fall and ku.at != "deflect":
                tl = ku.fall[0] + 0.45
                R.cues.append((video_time(R.frames, ku.fall[0]), "kunaiflesh" if ku.at not in ("shield", "wall") else "kunaidrop", dict(v=0.6)))
                R.cues.append((video_time(R.frames, tl), "kunaidrop", dict(v=0.5)))
        elif k == "smoke":
            R.smokes.append((t, kw, _smoke_puffs(t, kw, np.random.default_rng(int(t * 1000) % 9973))))
            R.cues.append((vt, "smoke", dict(v=kw.get("v", 1.0))))
        elif k == "wallhit":
            J = f.joints(kw["by"], t)
            wall = kw.get("x", f.scene.get("wall"))
            y = kw.get("y") or J["tip"][1]
            R.wallhits.append((t, (wall, y), np.random.default_rng(int(t * 997) % 9973)))
            R.cues.append((vt, "wallchop", dict(v=kw.get("v", 1.0))))
            R.fx.append((vt, "radial", dict(pt=(wall + 4, y), seed=seed)))
        elif k == "rage":
            R.rage[kw["who"]] = t


_BLUR = skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 6.0)


def _smoke_puffs(t0, kw, rng):
    n = kw.get("n", 22)
    r = kw.get("r", 140)
    out = []
    for i in range(n):
        a = rng.uniform(0, 2 * math.pi)
        d = r * math.sqrt(rng.uniform(0, 1)) * 0.8
        out.append(dict(dx=math.cos(a) * d * 1.0, dy=abs(math.sin(a)) * d * 0.8 + rng.uniform(0, r * 0.25),
                        rr=rng.uniform(0.32, 0.55) * r, delay=rng.uniform(0, 0.12),
                        vx=math.cos(a) * rng.uniform(8, 30), vy=rng.uniform(4, 20),
                        sh=rng.uniform(0.86, 1.0)))
    return out


def draw_front(R, c, t, flat):
    f = R.f
    # stuck / flying kunai
    for ku in getattr(R, "kunais", []):
        P = ku.pose(t)
        if P is None:
            continue
        (p, d) = P
        if t < ku.tf and not flat:      # speed streak behind the flying kunai
            line(c, p, (p[0] - d[0] * 70, p[1] - d[1] * 70), stroke(col("#ffffff", 0.55), 2.2))
        draw_kunai(c, p, d[0], d[1], ku.S, 1.0, flat)
    # wall gashes + splinters
    for t0, (wx, wy), rng in getattr(R, "wallhits", []):
        if t < t0:
            continue
        s = t - t0
        if not flat:
            p = skia.Path()
            p.moveTo(wx, wy + 9)
            p.lineTo(wx - 20, wy + 2)
            p.lineTo(wx, wy - 7)
            p.close()
            c.drawPath(p, fill(col("#2a1a10")))
            c.drawPath(p, stroke(col("#e8cfa0", 0.8), 1.4))
        if s < 1.0:
            r2 = np.random.default_rng(int(t0 * 991) % 9973)
            for i in range(11):
                vx, vy = r2.uniform(60, 330), r2.uniform(-40, 320)
                q = (wx + vx * s, wy + vy * s - 0.5 * 1300 * s * s)
                if q[1] < 0:
                    continue
                a = r2.uniform(0, 6.28) + s * r2.uniform(-12, 12)
                L = r2.uniform(5, 12)
                line(c, q, (q[0] + math.cos(a) * L, q[1] + math.sin(a) * L),
                     stroke(col(flat or "#c9a06a", max(0.0, 1 - s)), r2.uniform(2, 3.4)))
    # berserk eye glow + breath steam
    for who, tr0 in getattr(R, "rage", {}).items():
        if t < tr0 or flat:
            continue
        J = f.joints(who, t)
        if J["p"].get("headless", 0) > 0.5:
            continue
        ux, uy, rx, ry = _head_axes(J)
        Rh = R_HEAD * J["size"] * f.tracks[who][1].get("head", 1.0)
        e = (J["head"][0] + rx * 0.6 * Rh + ux * 0.12 * Rh, J["head"][1] + ry * 0.6 * Rh + uy * 0.12 * Rh)
        k = min(1.0, (t - tr0) / 0.3)
        c.drawCircle(e[0], e[1], 6.5 * k, fill(col("#ff3020", 0.28)))
        c.drawCircle(e[0], e[1], 2.2, fill(col("#ff4a30", k)))
    for who in f.ids:
        st = f.tracks[who][1]
        if st.get("kit") != "viking" or flat:
            continue
        J = f.joints(who, t)
        if J["p"].get("headless", 0) > 0.5 or J["p"].get("hidden"):
            continue
        ux, uy, rx, ry = _head_axes(J)
        Rh = R_HEAD * J["size"] * st.get("head", 1.0)
        m = (J["head"][0] + rx * 1.1 * Rh - ux * 0.35 * Rh, J["head"][1] + ry * 1.1 * Rh - uy * 0.35 * Rh)
        ph = (t % 1.6) / 1.6
        if ph < 0.45:
            u = ph / 0.45
            for j in range(3):
                q = (m[0] + rx * (6 + 18 * u + j * 5), m[1] + ry * (6 + 18 * u + j * 5) + 8 * u)
                c.drawCircle(q[0], q[1], 3 + 6 * u + j, fill(col("#ffffff", 0.32 * (1 - u))))
    # smoke clouds, in front of everything
    for t0, kw, puffs in getattr(R, "smokes", []):
        dur = kw.get("dur", 3.0)
        if not (t0 <= t < t0 + dur):
            continue
        s = t - t0
        fade_ = min(1.0, (t0 + dur - t) / (0.35 * dur))
        cx, cy = kw["x"], kw.get("y", 50)
        if s < 0.12 and not flat:   # the burst flash
            c.drawCircle(cx, cy, 40 + 300 * s, fill(col("#ffffff", 0.7 * (1 - s / 0.12))))
        for pf in puffs:
            ss = s - pf["delay"]
            if ss <= 0:
                continue
            g = 1 - math.exp(-ss * 9)
            rr = pf["rr"] * (0.25 + 0.75 * g) * (1 + 0.08 * ss)
            x = cx + pf["dx"] * g + pf["vx"] * ss
            y = cy + pf["dy"] * g + pf["vy"] * ss
            a = kw.get("alpha", 0.8) * fade_
            if flat:
                c.drawCircle(x, y, rr, fill(col(flat, a * 0.5)))
                continue
            p1 = fill(col("#a7afba", a * 0.8))
            p1.setMaskFilter(_BLUR)
            c.drawCircle(x, y - rr * 0.12, rr, p1)
            sh = int(215 * pf["sh"])
            p2 = fill(col("#%02x%02x%02x" % (sh, min(255, sh + 4), min(255, sh + 10)), a))
            p2.setMaskFilter(_BLUR)
            c.drawCircle(x - rr * 0.1, y + rr * 0.05, rr * 0.85, p2)



# ================================================================ village set (fight 11 v2)
# fight dict scene keys:
#   tower=dict(x, h)          a timber watchtower, platform top at y = h (stand: air=h)
#   hut=dict(x0, x1, h)       a turf-roofed hut, flat snowy roof at y = h (stand: air=h)
#   bank=dict(x, w, h)        a snowbank drawn in FRONT of the fighters (crash into it)
# events:
#   snowburst x, y, v, n, up      snow thrown up by a crash or a landing
#   snowkick by, on, tf, blind    a foot sweeps snow into his face (blinded until tf+blind)
#   axehead by, vx, vy, spin      the axe head is cut off and spins away, sticks in the snow
#   wallhit ... x=                any timber (hut roof beam) can take an axe bite
SNOW = "#f4f7fa"


def draw_tower(c, kw, flat):
    x, h = kw["x"], kw.get("h", 300)
    w = kw.get("w", 120)
    lo, hi = x - w / 2, x + w / 2
    if flat:
        c.drawRect(skia.Rect(lo, 0, hi, h + 150), fill(col(flat, 0.0)))
        return
    wood, dark = "#6b462b", "#4a3020"
    for lx in (lo + 8, hi - 8):                      # legs, splayed slightly
        line(c, (lx + (6 if lx < x else -6), h), (lx - (10 if lx < x else -10), 0), stroke(col(INK), 13))
        line(c, (lx + (6 if lx < x else -6), h), (lx - (10 if lx < x else -10), 0), stroke(col(wood), 9))
    for y0, y1 in ((20, h * 0.5), (h * 0.5, h - 12)):  # cross braces
        line(c, (lo + 6, y0), (hi - 6, y1), stroke(col(dark), 5))
        line(c, (hi - 6, y0), (lo + 6, y1), stroke(col(dark), 5))
    # ladder on the near leg
    for k in range(9):
        yy = 18 + k * (h - 30) / 9
        line(c, (hi - 22, yy), (hi + 4, yy), stroke(col(dark), 3))
    # platform, rail, posts, peaked roof with snow
    c.drawRect(skia.Rect(lo - 14, h - 12, hi + 14, h), fill(col(wood)))
    c.drawRect(skia.Rect(lo - 14, h - 12, hi + 14, h), stroke(col(INK), 2))
    c.drawRect(skia.Rect(lo - 14, h, hi + 14, h + 6), fill(col(SNOW)))
    for px in (lo - 8, hi + 8):
        line(c, (px, h), (px, h + 120), stroke(col(INK), 7))
        line(c, (px, h), (px, h + 120), stroke(col(wood), 4))
    line(c, (lo - 8, h + 40), (hi + 8, h + 40), stroke(col(dark), 5))
    rf = skia.Path()
    rf.moveTo(lo - 34, h + 116)
    rf.lineTo(x, h + 170)
    rf.lineTo(hi + 34, h + 116)
    rf.close()
    c.drawPath(rf, fill(col("#5a3a24")))
    c.drawPath(rf, stroke(col(INK), 2))
    sn = skia.Path()
    sn.moveTo(lo - 34, h + 118)
    sn.lineTo(x, h + 174)
    sn.lineTo(hi + 34, h + 118)
    sn.lineTo(hi + 20, h + 128)
    sn.lineTo(x, h + 160)
    sn.lineTo(lo - 20, h + 128)
    sn.close()
    c.drawPath(sn, fill(col(SNOW)))
    # a horn hanging from the rail
    c.drawCircle(hi - 10, h + 24, 5, fill(col("#e8dcc0")))


def draw_hut(c, kw, flat):
    x0, x1, h = kw["x0"], kw["x1"], kw.get("h", 180)
    if flat:
        c.drawRect(skia.Rect(x0, 0, x1, h), fill(col(flat, 0.0)))
        return
    eave = h - 34
    # plank walls
    c.drawRect(skia.Rect(x0, 0, x1, eave), fill(col("#7b5435")))
    n = max(4, int((x1 - x0) / 26))
    for k in range(1, n):
        xx = x0 + k * (x1 - x0) / n
        line(c, (xx, 2), (xx, eave - 2), stroke(col("#5c3c24"), 2))
    c.drawRect(skia.Rect(x0, 0, x1, eave), stroke(col(INK), 2.4))
    # door + a small window glowing warm
    dx = x0 + (x1 - x0) * 0.62
    c.drawRect(skia.Rect(dx - 22, 0, dx + 22, eave * 0.72), fill(col("#3d2716")))
    c.drawRect(skia.Rect(dx - 22, 0, dx + 22, eave * 0.72), stroke(col(INK), 2))
    wx = x0 + (x1 - x0) * 0.25
    c.drawRect(skia.Rect(wx - 14, eave * 0.45, wx + 14, eave * 0.7), fill(col("#f2b34a")))
    c.drawRect(skia.Rect(wx - 14, eave * 0.45, wx + 14, eave * 0.7), stroke(col(INK), 2))
    # beam ends under the eaves (the axe bites the left one)
    for bx_ in (x0 - 14, x1 + 4):
        c.drawRect(skia.Rect(bx_, eave - 12, bx_ + 10, eave + 2), fill(col("#5a3a24")))
        c.drawRect(skia.Rect(bx_, eave - 12, bx_ + 10, eave + 2), stroke(col(INK), 1.6))
    # turf roof: sloped ends, flat snowy top you can stand on
    rf = skia.Path()
    rf.moveTo(x0 - 26, eave)
    rf.lineTo(x0 + 18, h)
    rf.lineTo(x1 - 18, h)
    rf.lineTo(x1 + 26, eave)
    rf.close()
    c.drawPath(rf, fill(col("#55613a")))
    c.drawPath(rf, stroke(col(INK), 2.2))
    sn = skia.Path()
    sn.moveTo(x0 - 20, eave + 6)
    sn.lineTo(x0 + 18, h + 7)
    sn.lineTo(x1 - 18, h + 7)
    sn.lineTo(x1 + 20, eave + 6)
    sn.lineTo(x1 + 4, eave + 14)
    sn.lineTo(x0 - 4, eave + 14)
    sn.close()
    c.drawPath(sn, fill(col(SNOW)))
    # chimney smoke stack
    c.drawRect(skia.Rect(x1 - 60, h, x1 - 44, h + 26), fill(col("#4a4a4a")))


def draw_bank(c, kw, flat, t=0.0, dents=()):
    x, w, h = kw["x"], kw.get("w", 220), kw.get("h", 58)
    p = skia.Path()
    p.moveTo(x - w / 2, -6)
    p.cubicTo(x - w * 0.35, h * 0.9, x - w * 0.1, h * 1.08, x + w * 0.05, h)
    p.cubicTo(x + w * 0.25, h * 0.94, x + w * 0.4, h * 0.6, x + w / 2, -6)
    p.close()
    if flat:
        c.drawPath(p, fill(col(flat)))
        return
    c.drawPath(p, fill(col(SNOW)))
    c.drawPath(p, stroke(col("#b9c6d3"), 2.4))
    sh = skia.Path()
    sh.moveTo(x - w * 0.3, h * 0.35)
    sh.quadTo(x, h * 0.55, x + w * 0.3, h * 0.3)
    c.drawPath(sh, stroke(col("#d3dde7"), 3))


def _snow_particles(kw, rng):
    n = kw.get("n", 26)
    up = kw.get("up", 1.0)
    d = kw.get("dir", 0)
    out = []
    for i in range(n):
        if d:
            vx = d * rng.uniform(380, 820)
            vy = rng.uniform(60, 300)
        else:
            vx = rng.uniform(-320, 320) * kw.get("spread", 1.0)
            vy = rng.uniform(150, 560) * up
        out.append((vx, vy, rng.uniform(3, 8) * kw.get("size", 1.0), rng.uniform(0, 0.06)))
    return out


def prepare_village(R):
    from render import video_time
    f = R.f
    R.snowfx, R.axeheads, R.blind = [], [], []
    for t, k, kw in f.ev:
        vt = video_time(R.frames, t)
        rng = np.random.default_rng(int(t * 1000) % 9973 + 17)
        if k == "snowburst":
            R.snowfx.append((t, dict(kw), _snow_particles(kw, rng)))
            if not kw.get("quiet"):
                R.cues.append((vt, "thud", dict(v=kw.get("v", 0.8) * 0.8)))
                R.cues.append((vt, "skid", dict(v=kw.get("v", 0.8))))
        elif k == "step" and f.scene.get("step_snow") and kw.get("who") in f.ids:
            # heavy feet kick up a little snow where they land (no extra sound)
            st = f.tracks[kw["who"]][1]
            m_ = st.get("weight", {}).get("mass", 1.0)
            J = f.joints(kw["who"], t)
            ft = min((J["ftf"], J["ftb"]), key=lambda q: q[1])
            if ft[1] < 12:
                k2 = dict(x=ft[0], y=4, n=int(4 + 4 * m_), v=0.1 * m_, up=0.22 * m_, spread=0.35, size=0.45)
                R.snowfx.append((t, k2, _snow_particles(k2, rng)))
        elif k == "ground" and f.scene.get("step_snow") and kw.get("x") is not None:
            k2 = dict(x=kw["x"], y=4, n=10, v=0.25, up=0.45, spread=0.6, size=0.6)     # landings throw snow
            R.snowfx.append((t, k2, _snow_particles(k2, rng)))
        elif k == "snowkick":
            J = f.joints(kw["by"], t)
            d = 1 if J["facing"] > 0 else -1
            src = J.get("ftf", J["hip"])
            k2 = dict(kw, x=src[0], y=max(8, src[1]), dir=d, n=kw.get("n", 34))
            R.snowfx.append((t, k2, _snow_particles(k2, rng)))
            R.cues.append((vt, "skid", dict(v=1.0)))
            R.cues.append((video_time(R.frames, kw.get("tf", t + 0.15)), "dust", dict(v=0.6)))
            R.blind.append((kw.get("tf", t + 0.15), kw.get("tf", t + 0.15) + kw.get("blind", 1.4),
                            kw.get("on") or f.other(kw["by"])))
        elif k == "axehead":
            J = f.joints(kw["by"], t)
            S = J["size"]
            R.axeheads.append(dict(t0=t, p=J["tip"], d=J["sw_dir"], f=J["facing"], S=S,
                                   vx=kw.get("vx", 300), vy=kw.get("vy", 420),
                                   spin=kw.get("spin", 900), style=f.tracks[kw["by"]][1],
                                   land=None))
            R.cues.append((vt, "kunaiclink", dict(v=1.0)))
            R.cues.append((vt, "wallchop", dict(v=0.7)))
    for ah in R.axeheads:     # where it lands: solve the ballistic fall once
        vy, y0 = ah["vy"], ah["p"][1]
        tl = (vy + math.sqrt(vy * vy + 2 * G_K * max(0, y0 - 14))) / G_K
        ah["tl"] = tl
        R.cues.append((video_time(R.frames, ah["t0"] + tl), "kunaidrop", dict(v=1.0)))


def _rot(d, a):
    ca, sa = math.cos(a), math.sin(a)
    return (d[0] * ca - d[1] * sa, d[0] * sa + d[1] * ca)


def draw_front_village(R, c, t, flat):
    sc = getattr(R.f, "scene", None) or {}
    # flying / stuck axe head
    for ah in getattr(R, "axeheads", []):
        s = t - ah["t0"]
        if s < 0:
            continue
        s2 = min(s, ah["tl"])
        p = (ah["p"][0] + ah["vx"] * s2, ah["p"][1] + ah["vy"] * s2 - 0.5 * G_K * s2 * s2)
        a = math.radians(ah["spin"]) * s2 * (-ah["f"])
        d = _rot(ah["d"], a)
        if s < ah["tl"] and not flat:
            line(c, p, (p[0] - ah["vx"] * 0.04, p[1] - (ah["vy"] - G_K * s2) * 0.04),
                 stroke(col("#ffffff", 0.45), 3))
        _axe_head(c, p, d, ah["f"], ah["S"], ah["style"], 1.0, flat)
    if sc.get("bank") and t < sc["bank"].get("front_until", 1e9):
        draw_bank(c, sc["bank"], flat, t)
    # snow sprays
    for t0, kw, parts in getattr(R, "snowfx", []):
        s = t - t0
        if not (0 <= s < 1.3) or flat:
            continue
        x0, y0 = kw["x"], kw.get("y", 10)
        g = 900 if not kw.get("dir") else 700
        for vx, vy, r, dl in parts:
            ss = s - dl
            if ss <= 0:
                continue
            q = (x0 + vx * ss, y0 + vy * ss - 0.5 * g * ss * ss)
            if q[1] < 0:
                continue
            c.drawCircle(q[0], q[1], r * (1 + ss), fill(col(SNOW, max(0.0, 0.95 - ss / 1.2))))
        if s < 0.7:
            pf = fill(col("#ffffff", 0.45 * (1 - s / 0.7)))
            pf.setMaskFilter(_BLUR)
            sz = kw.get("size", 1.0)
            c.drawCircle(x0 + kw.get("dir", 0) * 60 * s, y0 + (20 + 60 * s) * sz, (40 + 120 * s) * sz, pf)
    # snow plastered on a blinded face
    for b0, b1, who in getattr(R, "blind", []):
        if not (b0 <= t < b1) or flat:
            continue
        J = R.f.joints(who, t)
        if J["p"].get("headless", 0) > 0.5:
            continue
        a = min(1, (t - b0) / 0.08, (b1 - t) / 0.4)
        ux, uy, rx, ry = _head_axes(J)
        Rh = R_HEAD * J["size"] * R.f.tracks[who][1].get("head", 1.0)
        for (u, v_, rr) in ((0.55, 0.15, 0.42), (0.85, -0.2, 0.32), (0.3, -0.35, 0.3), (0.95, 0.35, 0.26)):
            q = (J["head"][0] + rx * u * Rh + ux * v_ * Rh, J["head"][1] + ry * u * Rh + uy * v_ * Rh)
            c.drawCircle(q[0], q[1], rr * Rh, fill(col(SNOW, 0.95 * a)))
