"""Fight 10 gear: Roman retiarius gladiator vs Spartan hoplite (c. 480 BC).

Historical notes this module follows (sources: Wikipedia "Retiarius",
Encyclopaedia Romana; acoup.blog "This. Isn't. Sparta."; timetrips.co.uk):

RETIARIUS (net fighter, 1st-2nd c. AD)
  * no helmet, no shield, face bare, barefoot
  * manica (quilted linen arm guard) on the LEFT arm, galerus (bronze
    shoulder plate standing up past the neck) on the LEFT shoulder: left is
    the trident arm, so here they sit on the weapon (front) arm
  * subligaculum (white loincloth) held by a wide balteus (belt)
  * fasciae: cloth bindings on the lower legs
  * trident (fuscina) about as tall as a man, held two-handed, left hand
    forward; round cast net (~3 m, lead weights on the rim, a drawcord tied
    to the right wrist); pugio dagger as the last weapon
SPARTAN HOPLITE (Thermopylae era)
  * bronze Corinthian helmet (eye holes, nasal, long cheek pieces, neck
    flare) with a front-to-back horsehair crest; long hair under the helmet
    (Herodotus 7.208: they combed their hair before Thermopylae), beard
  * aspis: ~90 cm round, bronze-faced, wide flat rim, porpax (arm band) at
    the centre, Lambda for Lakedaimon (attested later in the 5th c., kept
    because it is the Spartan sign)
  * linothorax (layered linen cuirass) with shoulder flaps and pteruges,
    crimson tunic, bronze greaves
  * dory ~2.4 m: leaf-shaped iron head, bronze sauroter butt spike, held
    overhand one-handed; xiphos (leaf-bladed short sword) as backup
  * red cloak (phoinikis): taken off before fighting
"""
import math

import skia

from draw import col, fill, line, polyline, stroke
from rig import R_HEAD, d

BRONZE = "#c9973a"
BRONZE_D = "#5a3a12"
BRONZE_HI = "#f0cf7a"
CRIMSON = "#a3161d"
LINEN = "#efe6cf"
INK = "#20140c"


def _frame(J):
    """Spine frame: (ux, uy) up the torso, (rx, ry) forward, torso length."""
    hx, hy = J["hip"]
    nx, ny = J["neck"]
    L = max(1e-6, math.hypot(nx - hx, ny - hy))
    ux, uy = (nx - hx) / L, (ny - hy) / L
    f = J["facing"]
    return ux, uy, uy * f, -ux * f, L


def _P(J):
    hx, hy = J["hip"]
    ux, uy, rx, ry, L = _frame(J)

    def P(a, b):   # a along the spine from the hip, b forward
        return (hx + ux * a + rx * b, hy + uy * a + ry * b)
    return P, L


def _poly(c, pts, fc, oc=None, w=2.0, alpha=1.0, close=True):
    p = skia.Path()
    p.moveTo(*pts[0])
    for q in pts[1:]:
        p.lineTo(*q)
    if close:
        p.close()
    if fc:
        c.drawPath(p, fill(col(fc, alpha)))
    if oc:
        c.drawPath(p, stroke(col(oc, alpha), w))
    return p


def _along(a, b, u):
    return (a[0] + (b[0] - a[0]) * u, a[1] + (b[1] - a[1]) * u)


def _band(c, a, b, u0, u1, w, color, alpha=1.0, cap=skia.Paint.kButt_Cap):
    line(c, _along(a, b, u0), _along(a, b, u1), stroke(col(color, alpha), w, cap))


def _head_axes(J):
    p = J["p"]
    a = p["H"] + p.get("rot", 0)
    ux, uy = d(a)
    ux *= J["facing"]
    rx, ry = d(a + 90)
    rx *= J["facing"]
    return ux, uy, rx, ry


# ================================================================ outlines
def outline_limbs(c, J, keys, style, W, alpha=1.0):
    """Dark ink line under bare limbs so skin reads on the arena sand."""
    oc = style.get("outline")
    if not oc:
        return
    polyline(c, [J[k] for k in keys], stroke(col(oc, alpha), W + 3.2 * J["size"]))


# ================================================================ legs
def leg_gear(c, J, side, style, alpha=1.0, flat=None):
    kit = style.get("kit")
    if kit in ("ninja", "viking"):
        import norse
        return norse.leg_gear(c, J, side, style, alpha, flat)
    S = J["size"]
    W = style.get("limb", 8.5) * S
    kn, ft = J["kn" + side], J["ft" + side]
    if kit == "hoplite":
        # bronze greave from the knee cap to the ankle, flaring over the calf
        g0, g1 = _along(kn, ft, -0.06), _along(kn, ft, 0.9)
        line(c, g0, g1, stroke(col(flat or BRONZE_D, alpha), W + 4.6 * S, skia.Paint.kButt_Cap))
        line(c, g0, g1, stroke(col(flat or BRONZE, alpha), W + 2.0 * S, skia.Paint.kButt_Cap))
        if not flat:
            line(c, _along(kn, ft, 0.1), _along(kn, ft, 0.75),
                 stroke(col(BRONZE_HI, alpha * 0.8), 1.6 * S))
            c.drawCircle(kn[0], kn[1], 4.4 * S, fill(col(BRONZE, alpha)))
            c.drawCircle(kn[0], kn[1], 4.4 * S, stroke(col(BRONZE_D, alpha), 1.6 * S))
    elif kit == "retiarius":
        # fasciae: cloth bindings wound round the shin, plus an ankle band
        line(c, _along(kn, ft, 0.12), _along(kn, ft, 0.92),
             stroke(col(flat or LINEN, alpha), W + 1.2 * S, skia.Paint.kButt_Cap))
        if not flat:
            for u in (0.22, 0.38, 0.54, 0.70, 0.86):
                q0 = _along(kn, ft, u)
                dx, dy = ft[0] - kn[0], ft[1] - kn[1]
                Ln = max(1e-6, math.hypot(dx, dy))
                nx, ny = -dy / Ln, dx / Ln
                a = (q0[0] + nx * W * 0.62, q0[1] + ny * W * 0.62 + 2 * S)
                b = (q0[0] - nx * W * 0.62, q0[1] - ny * W * 0.62 - 2 * S)
                line(c, a, b, stroke(col("#b8a888", alpha), 1.3 * S))
        c.drawCircle(kn[0], kn[1], 0.1, fill(col("#000000", 0)))


# ================================================================ torso
def torso_gear(c, J, style, alpha=1.0, flat=None):
    kit = style.get("kit")
    if kit in ("ninja", "viking"):
        import norse
        return norse.torso_gear(c, J, style, alpha, flat)
    if kit == "retiarius":
        _retiarius_hips(c, J, style, alpha, flat)
    elif kit == "hoplite":
        _hoplite_torso(c, J, style, alpha, flat)


def _retiarius_hips(c, J, style, alpha, flat):
    P, L = _P(J)
    S = J["size"]
    w = 8.5 * S
    # subligaculum: linen wrapped round the hips, a front flap hanging
    _poly(c, [P(9 * S, -w), P(9 * S, w + 1 * S), P(-6 * S, w + 3 * S), P(-15 * S, w * 0.2),
              P(-10 * S, -w * 0.3), P(-8 * S, -w - 1 * S)], flat or "#f3eee2", flat or INK, 1.8 * S, alpha)
    if not flat:
        line(c, P(4 * S, w * 0.7), P(-13 * S, w * 0.3), stroke(col("#c9c0ad", alpha), 1.3 * S))
        line(c, P(4 * S, -w * 0.4), P(-6 * S, -w * 0.7), stroke(col("#c9c0ad", alpha), 1.3 * S))
    # balteus: wide belt, bronze plates
    _poly(c, [P(15 * S, -w - 1 * S), P(15 * S, w + 1.5 * S), P(7 * S, w + 2 * S), P(7 * S, -w - 1.5 * S)],
          flat or "#7a4a22", flat or INK, 1.8 * S, alpha)
    if not flat:
        for b in (-0.55, 0.0, 0.55):
            q = P(11 * S, b * w)
            c.drawCircle(q[0], q[1], 1.7 * S, fill(col(BRONZE_HI, alpha)))
        # pugio in the belt (sheathed while he has the trident)
        if J["p"].get("alt", 0) < 0.5:
            line(c, P(13 * S, -w - 2 * S), P(0 * S, -w - 9 * S), stroke(col("#3a2414", alpha), 3.4 * S))
            c.drawCircle(*P(14 * S, -w - 1.5 * S), 2.2 * S, fill(col(BRONZE, alpha)))


def _hoplite_torso(c, J, style, alpha, flat):
    P, L = _P(J)
    S = J["size"]
    w = 10.5 * S
    dark = flat or INK
    # crimson tunic hem below the armour
    _poly(c, [P(4 * S, -w - 1 * S), P(4 * S, w + 1 * S), P(-20 * S, w + 5 * S), P(-21 * S, -w - 4 * S)],
          flat or CRIMSON, dark, 1.8 * S, alpha)
    # pteruges: linen strips hanging from the waist in a row
    n = 5
    for k in range(n):
        b0 = -w + (2 * w) * k / n
        b1 = b0 + 2 * w / n - 0.8 * S
        _poly(c, [P(5 * S, b0), P(5 * S, b1), P(-13 * S, b1 + 1.4 * S), P(-13 * S, b0 + 0.6 * S)],
              flat or LINEN, dark, 1.4 * S, alpha)
    # linothorax body: tube from the waist to the armpits
    body = [P(4 * S, -w), P(L - 6 * S, -w + 1 * S), P(L - 4 * S, w - 1 * S), P(4 * S, w + 1 * S)]
    _poly(c, body, flat or LINEN, dark, 2.0 * S, alpha)
    if not flat:
        # crimson border bands at the waist and chest, a meander dot row
        line(c, P(9 * S, -w + 0.5 * S), P(9 * S, w + 0.5 * S), stroke(col(CRIMSON, alpha), 3.0 * S, skia.Paint.kButt_Cap))
        line(c, P(L - 9 * S, -w + 1.5 * S), P(L - 9 * S, w - 1 * S), stroke(col(CRIMSON, alpha), 2.2 * S, skia.Paint.kButt_Cap))
        for k in range(4):
            q = P(L * 0.52, -w * 0.6 + k * w * 0.4)
            c.drawCircle(q[0], q[1], 1.1 * S, fill(col("#b0a88e", alpha)))
    # shoulder flap (epomis), laced down to the chest
    _poly(c, [P(L - 1 * S, -w * 0.9), P(L + 2 * S, w * 0.2), P(L - 12 * S, w * 0.75), P(L - 13 * S, -w * 0.2)],
          flat or LINEN, dark, 1.8 * S, alpha)
    if not flat:
        line(c, P(L - 12 * S, w * 0.75), P(L - 16 * S, w * 0.95), stroke(col(CRIMSON, alpha), 1.6 * S))


def scabbard_xiphos(c, J, style, alpha=1.0, flat=None):
    """Xiphos scabbard hung from a baldric, sitting high under the arm, angled
    back (drawn behind the torso)."""
    if J["p"].get("alt", 0) > 0.5:
        sheathed = False
    else:
        sheathed = True
    P, L = _P(J)
    S = J["size"]
    a, b = P(L * 0.48, -12 * S), P(L * 0.05, -26 * S)
    line(c, a, b, stroke(col(flat or INK, alpha), 7.2 * S))
    line(c, a, b, stroke(col(flat or "#3b2516", alpha), 5.0 * S))
    c.drawCircle(b[0], b[1], 3.0 * S, fill(col(flat or BRONZE, alpha)))
    if sheathed:
        h = P(L * 0.62, -6 * S)
        line(c, a, h, stroke(col(flat or INK, alpha), 4.0 * S))
        c.drawCircle(h[0], h[1], 2.8 * S, fill(col(flat or BRONZE, alpha)))
    # baldric strap over the shoulder
    if not flat:
        line(c, P(L - 2 * S, 6 * S), a, stroke(col("#6a4422", alpha * 0.9), 2.0 * S))


# ================================================================ heads
def head_gear(c, J, style, alpha=1.0, flat=None):
    kit = style.get("kit")
    if kit in ("ninja", "viking"):
        import norse
        return norse.head_gear(c, J, style, alpha, flat)
    hx, hy = J["head"]
    S = J["size"]
    R = R_HEAD * S * style.get("head", 1.0)
    ux, uy, rx, ry = _head_axes(J)

    def P(a, b):  # a forward, b up, in head radii
        return (hx + rx * a * R + ux * b * R, hy + ry * a * R + uy * b * R)
    if kit == "retiarius":
        # short dark curly hair on the crown and the back of the head
        hc = flat or style.get("hair", "#2a1a10")
        p = skia.Path()
        p.moveTo(*P(0.75, 0.62))
        p.quadTo(*P(0.2, 1.28), *P(-0.6, 0.95))
        p.quadTo(*P(-1.2, 0.4), *P(-0.95, -0.35))
        p.lineTo(*P(-0.55, -0.15))
        p.quadTo(*P(-0.25, 0.55), *P(0.75, 0.62))
        p.close()
        c.drawPath(p, fill(col(hc, alpha)))
        if not flat:
            for a_, b_ in ((-0.2, 1.02), (-0.7, 0.75), (0.25, 0.98), (-0.95, 0.2)):
                q = P(a_, b_)
                c.drawCircle(q[0], q[1], 2.2 * S, fill(col(hc, alpha)))
            # short beard along the jaw
            bp = skia.Path()
            bp.moveTo(*P(-0.35, -0.45))
            bp.quadTo(*P(0.3, -1.12), *P(0.78, -0.55))
            bp.quadTo(*P(0.3, -0.7), *P(-0.35, -0.45))
            c.drawPath(bp, fill(col(hc, alpha)))
            e = P(0.62, 0.18)
            c.drawCircle(e[0], e[1], 1.5 * S, fill(col(INK, alpha)))
    elif kit == "hoplite":
        corinthian(c, P, R, S, style, alpha, flat)


def corinthian(c, P, R, S, style, alpha=1.0, flat=None):
    """Corinthian helmet in profile, facing +a: domed skull, eye hole, nasal,
    long cheek piece to the jaw, flared neck guard, crest on a stilt."""
    br, dk = flat or BRONZE, flat or BRONZE_D
    crest = flat or style.get("crest", CRIMSON)
    # crest: a tall horsehair fan front to back, its tail hanging down the back
    stalk = P(-0.05, 1.12)
    cp = skia.Path()
    cp.moveTo(*P(0.85, 1.35))
    cp.quadTo(*P(0.55, 2.35), *P(-0.6, 2.3))
    cp.quadTo(*P(-1.6, 2.1), *P(-1.95, 0.95))
    cp.quadTo(*P(-2.05, 0.1), *P(-1.7, -0.6))
    cp.quadTo(*P(-1.35, 0.6), *P(-0.95, 1.2))
    cp.quadTo(*P(0.0, 1.32), *P(0.85, 1.35))
    cp.close()
    c.drawPath(cp, fill(col(crest, alpha)))
    if not flat:
        c.drawPath(cp, stroke(col("#4a0a0d", alpha), 1.6 * S))
        for k in range(5):     # horsehair strands
            u = k / 5
            a0 = P(0.6 - 1.5 * u, 1.45 + 0.6 * math.sin(math.pi * (0.35 + 0.6 * u)))
            a1 = P(0.3 - 1.9 * u, 1.38 + 0.45 * math.sin(math.pi * (0.25 + 0.6 * u)) - u * 0.9)
            line(c, a0, a1, stroke(col("#d8343a", alpha * 0.7), 1.2 * S))
    line(c, stalk, P(-0.15, 1.4), stroke(col(dk, alpha), 3.0 * S))
    # helmet shell
    hp = skia.Path()
    hp.moveTo(*P(-1.05, -1.0))                          # back of the neck guard
    hp.quadTo(*P(-1.25, 0.2), *P(-0.85, 0.85))          # back of the skull
    hp.quadTo(*P(-0.1, 1.38), *P(0.75, 0.95))           # dome
    hp.quadTo(*P(1.12, 0.62), *P(1.12, 0.22))           # brow
    hp.lineTo(*P(1.18, -0.42))                          # nasal
    hp.lineTo(*P(1.0, -0.42))
    hp.lineTo(*P(0.98, -0.08))                          # gap between nasal and cheek
    hp.lineTo(*P(0.86, -0.12))
    hp.quadTo(*P(1.08, -0.6), *P(0.92, -1.25))           # cheek piece front edge
    hp.quadTo(*P(0.55, -1.32), *P(0.2, -1.05))           # jaw
    hp.quadTo(*P(-0.2, -0.85), *P(-0.6, -0.95))
    hp.quadTo(*P(-0.9, -1.0), *P(-1.32, -1.28))          # neck flare
    hp.close()
    c.drawPath(hp, fill(col(br, alpha)))
    c.drawPath(hp, stroke(col(dk, alpha), 2.0 * S))
    if flat:
        return
    # eye hole: almond, opening at the front
    ep = skia.Path()
    ep.moveTo(*P(0.3, 0.1))
    ep.quadTo(*P(0.7, 0.42), *P(1.13, 0.2))
    ep.lineTo(*P(1.12, -0.02))
    ep.quadTo(*P(0.68, -0.08), *P(0.3, 0.1))
    ep.close()
    c.drawPath(ep, fill(col("#120a06", alpha)))
    # brow ridge, cheek-piece line and a highlight on the dome
    q = skia.Path()
    q.moveTo(*P(-0.75, 0.42))
    q.quadTo(*P(0.2, 0.62), *P(1.1, 0.42))
    c.drawPath(q, stroke(col(dk, alpha * 0.7), 1.4 * S))
    q2 = skia.Path()
    q2.moveTo(*P(-0.4, 0.3))
    q2.quadTo(*P(-0.55, -0.4), *P(-0.2, -0.95))
    c.drawPath(q2, stroke(col(dk, alpha * 0.55), 1.2 * S))
    h = skia.Path()
    h.moveTo(*P(-0.55, 0.85))
    h.quadTo(*P(-0.05, 1.18), *P(0.45, 0.98))
    c.drawPath(h, stroke(col(BRONZE_HI, alpha * 0.9), 2.0 * S))
    # beard showing under the cheek pieces
    bd = skia.Path()
    bd.moveTo(*P(0.25, -1.08))
    bd.quadTo(*P(0.55, -1.75), *P(0.9, -1.3))
    bd.quadTo(*P(0.62, -1.3), *P(0.25, -1.08))
    c.drawPath(bd, fill(col(style.get("hair", "#2a1a10"), alpha)))


# ================================================================ arms
def arm_gear(c, J, style, alpha=1.0, flat=None):
    """After the front arm: the retiarius' manica and galerus."""
    if style.get("kit") in ("ninja", "viking"):
        import norse
        return norse.arm_gear(c, J, style, alpha, flat)
    if style.get("kit") != "retiarius":
        return
    S = J["size"]
    W = style.get("limb", 8.5) * S
    sho, elf, haf = J["sho"], J["elf"], J["haf"]
    # manica: quilted linen sleeve, shoulder to wrist, cross-stitched in bands
    for a, b in ((sho, elf), (elf, haf)):
        line(c, a, b, stroke(col(flat or INK, alpha), W + 4.4 * S))
    for a, b in ((sho, elf), (elf, haf)):
        line(c, a, b, stroke(col(flat or "#e9dfc6", alpha), W + 1.6 * S))
    if not flat:
        for a, b in ((sho, elf), (elf, haf)):
            dx, dy = b[0] - a[0], b[1] - a[1]
            Ln = max(1e-6, math.hypot(dx, dy))
            nx, ny = -dy / Ln, dx / Ln
            for u in (0.25, 0.5, 0.75):
                q = _along(a, b, u)
                line(c, (q[0] + nx * W * 0.6, q[1] + ny * W * 0.6),
                     (q[0] - nx * W * 0.6, q[1] - ny * W * 0.6), stroke(col("#a8987a", alpha), 1.3 * S))
        c.drawCircle(haf[0], haf[1], 3.6 * S, fill(col(style["body"], alpha)))
    # galerus: bronze plate strapped on the shoulder, standing up beside the
    # head and curving out away from it (protects neck and face from the side)
    P, L = _P(J)
    ux, uy, rx, ry, _ = _frame(J)
    base = (sho[0], sho[1])

    def G(a, b):   # a up the spine, b forward, from the shoulder
        return (base[0] + ux * a + rx * b, base[1] + uy * a + ry * b)
    pts = [G(-7 * S, -6 * S), G(-7 * S, 7 * S), G(4 * S, 8 * S), G(19 * S, 3 * S),
           G(24 * S, -4 * S), G(21 * S, -9 * S), G(8 * S, -9 * S)]
    p = _poly(c, pts, flat or BRONZE, flat or BRONZE_D, 2.0 * S, alpha)
    if not flat:
        line(c, G(18 * S, 1 * S), G(-2 * S, 4 * S), stroke(col(BRONZE_HI, alpha * 0.9), 1.6 * S))
        for a_, b_ in ((4, -5), (12, -6), (19, -6)):
            q = G(a_ * S, b_ * S)
            c.drawCircle(q[0], q[1], 1.3 * S, fill(col(BRONZE_D, alpha)))


# ================================================================ aspis
def aspis_frame(J):
    """Centre of the aspis (the porpax is on the forearm, near the elbow;
    the hand holds the antilabe near the rim) and its radius."""
    S = J["size"]
    elb, hab = J["elb"], J["hab"]
    c = _along(elb, hab, 0.45)
    fwd = J["facing"] * 9 * S
    return (c[0] + fwd, c[1] + 2 * S), 40 * S


def draw_aspis(c, J, style, alpha=1.0, flat=None, center=None, tilt=0.0, squash=1.0):
    (cx, cy), R = aspis_frame(J) if center is None else (center, 40 * J["size"])
    S = J["size"]
    c.save()
    c.translate(cx, cy)
    c.rotate(tilt)
    c.scale(squash, 1.0)
    if flat:
        c.drawCircle(0, 0, R, fill(col(flat, alpha)))
        c.restore()
        return
    if style.get("shield_paint") == "viking":
        import norse
        norse.draw_round(c, R, S, style, alpha)
        c.restore()
        return
    face = skia.Paint(AntiAlias=True)
    face.setShader(skia.GradientShader.MakeRadial(
        (-R * 0.3, R * 0.35), R * 1.25,
        [col("#f3d488", alpha).toColor(), col(BRONZE, alpha).toColor(), col("#8a5f1e", alpha).toColor()],
        [0.0, 0.55, 1.0]))
    c.drawCircle(0, 0, R, face)
    c.drawCircle(0, 0, R, stroke(col(BRONZE_D, alpha), 3.0 * S))
    # wide flat rim (offset band typical of the aspis)
    c.drawCircle(0, 0, R - 4.2 * S, stroke(col("#7a521a", alpha), 2.0 * S))
    c.drawCircle(0, 0, R - 2.1 * S, stroke(col(BRONZE_HI, alpha * 0.6), 1.2 * S))
    # Lambda, painted crimson
    lam = style.get("lambda", CRIMSON)
    k = R * 0.56
    p = skia.Path()
    p.moveTo(-k * 0.78, -k * 0.86)
    p.lineTo(0, k * 0.92)
    p.lineTo(k * 0.78, -k * 0.86)
    # y is up in world coords: the apex sits at the top
    c.drawPath(p, stroke(col(lam, alpha), 7.0 * S, skia.Paint.kButt_Cap))
    # rivets on the rim
    for i in range(12):
        a = i * math.pi / 6
        c.drawCircle(math.cos(a) * (R - 3.2 * S), math.sin(a) * (R - 3.2 * S), 0.9 * S,
                     fill(col(BRONZE_D, alpha)))
    c.restore()


# ================================================================ weapons
def draw_polearm(c, J, style, alpha=1.0, flat=None):
    kind = style.get("spear_kind")
    if J["p"].get("alt", 0) > 0.5:
        return draw_short(c, J, style, alpha, flat)
    if J["p"].get("nosw", 0) > 0.5:
        return
    S = J["size"]
    butt, tip, haf = J["hilt0"], J["tip"], J["haf"]
    L = math.hypot(tip[0] - butt[0], tip[1] - butt[1])
    ux, uy = (tip[0] - butt[0]) / L, (tip[1] - butt[1]) / L
    nx, ny = -uy, ux
    dark = flat or "#1d1612"
    if kind == "trident":
        hl = 24 * S
        hb = (tip[0] - ux * hl, tip[1] - uy * hl)
        line(c, butt, hb, stroke(col(dark, alpha), 6.0 * S))
        line(c, butt, hb, stroke(col(flat or style.get("wood", "#7b5634"), alpha), 3.4 * S))
        st = flat or style.get("steel", "#dfe5ea")
        # socket + crossbar
        line(c, (hb[0] - ux * 7 * S, hb[1] - uy * 7 * S), hb, stroke(col(dark, alpha), 6.4 * S, skia.Paint.kButt_Cap))
        line(c, (hb[0] - ux * 6 * S, hb[1] - uy * 6 * S), hb, stroke(col(st, alpha), 4.0 * S, skia.Paint.kButt_Cap))
        cb0 = (hb[0] - nx * 9 * S, hb[1] - ny * 9 * S)
        cb1 = (hb[0] + nx * 9 * S, hb[1] + ny * 9 * S)
        line(c, cb0, cb1, stroke(col(dark, alpha), 5.0 * S))
        line(c, cb0, cb1, stroke(col(st, alpha), 2.8 * S))
        for side, ln in ((-1, 0.86), (0, 1.0), (1, 0.86)):
            b0 = (hb[0] + nx * 8 * S * side, hb[1] + ny * 8 * S * side)
            e = (b0[0] + ux * hl * ln, b0[1] + uy * hl * ln)
            line(c, b0, e, stroke(col(dark, alpha), 4.4 * S))
            line(c, b0, e, stroke(col(st, alpha), 2.2 * S))
            # barb
            bb = (e[0] - ux * 5 * S - nx * 3 * S * (side or 1), e[1] - uy * 5 * S - ny * 3 * S * (side or 1))
            line(c, e, bb, stroke(col(dark, alpha), 2.6 * S))
        return
    # dory: ash shaft, leaf iron head, bronze sauroter
    hl = style.get("head_len", 26) * S
    hb = (tip[0] - ux * hl, tip[1] - uy * hl)
    sl = 17 * S
    sb = (butt[0] + ux * sl, butt[1] + uy * sl)
    line(c, sb, hb, stroke(col(dark, alpha), 6.0 * S))
    line(c, sb, hb, stroke(col(flat or style.get("wood", "#a77a48"), alpha), 3.4 * S))
    # grip binding at the hand
    if not flat:
        line(c, _along(butt, tip, 0.33), _along(butt, tip, 0.40), stroke(col("#5a3418", alpha), 4.6 * S, skia.Paint.kButt_Cap))
    # sauroter: four-sided bronze spike
    sp = [(sb[0] + nx * 3.2 * S, sb[1] + ny * 3.2 * S), (sb[0] - nx * 3.2 * S, sb[1] - ny * 3.2 * S), butt]
    _poly(c, sp, flat or BRONZE, dark, 1.6 * S, alpha)
    # leaf-shaped head with a midrib and a socket
    w = 5.2 * S
    m = (hb[0] + ux * hl * 0.42, hb[1] + uy * hl * 0.42)
    leaf = skia.Path()
    leaf.moveTo(*hb)
    leaf.quadTo(m[0] + nx * w * 1.4, m[1] + ny * w * 1.4, tip[0], tip[1])
    leaf.quadTo(m[0] - nx * w * 1.4, m[1] - ny * w * 1.4, hb[0], hb[1])
    leaf.close()
    c.drawPath(leaf, fill(col(flat or style.get("steel", "#d9dde0"), alpha)))
    c.drawPath(leaf, stroke(col(dark, alpha), 1.8 * S))
    if not flat:
        line(c, hb, _along(hb, tip, 0.85), stroke(col("#8d969d", alpha), 1.2 * S))
    line(c, (hb[0] - ux * 5 * S, hb[1] - uy * 5 * S), hb, stroke(col(dark, alpha), 5.6 * S, skia.Paint.kButt_Cap))


def draw_short(c, J, style, alpha=1.0, flat=None):
    """Backup blade, held in the front hand: xiphos (leaf blade, cross guard,
    disc pommel) or pugio (broad waisted dagger)."""
    S = J["size"]
    sx, sy = J["sw_dir"]
    haf = J["haf"]
    kind = style.get("alt_kind", "xiphos")
    g = (haf[0] + sx * 6 * S, haf[1] + sy * 6 * S)
    tip = J["tip"]
    bl = math.hypot(tip[0] - g[0], tip[1] - g[1])
    pom = (haf[0] - sx * 7 * S, haf[1] - sy * 7 * S)
    nx, ny = -sy, sx
    dark = flat or "#1d1612"
    steel = flat or ("#d6dbe0" if kind == "pugio" else "#e0c27a" if style.get("bronze_blade") else "#dfe4e8")
    wide = 4.0 * S if kind == "xiphos" else 5.2 * S
    m1 = (g[0] + sx * bl * 0.62, g[1] + sy * bl * 0.62)   # leaf widest point
    m0 = (g[0] + sx * bl * 0.18, g[1] + sy * bl * 0.18)
    p = skia.Path()
    p.moveTo(g[0] + nx * wide * 0.8, g[1] + ny * wide * 0.8)
    if kind == "xiphos":
        p.lineTo(m0[0] + nx * wide * 0.7, m0[1] + ny * wide * 0.7)
        p.quadTo(m1[0] + nx * wide * 1.45, m1[1] + ny * wide * 1.45, tip[0], tip[1])
        p.quadTo(m1[0] - nx * wide * 1.45, m1[1] - ny * wide * 1.45, m0[0] - nx * wide * 0.7, m0[1] - ny * wide * 0.7)
    else:
        p.lineTo(m0[0] + nx * wide * 0.65, m0[1] + ny * wide * 0.65)
        p.lineTo(m1[0] + nx * wide * 0.85, m1[1] + ny * wide * 0.85)
        p.lineTo(*tip)
        p.lineTo(m1[0] - nx * wide * 0.85, m1[1] - ny * wide * 0.85)
        p.lineTo(m0[0] - nx * wide * 0.65, m0[1] - ny * wide * 0.65)
    p.lineTo(g[0] - nx * wide * 0.8, g[1] - ny * wide * 0.8)
    p.close()
    c.drawPath(p, fill(col(steel, alpha)))
    c.drawPath(p, stroke(col(dark, alpha), 1.8 * S))
    if not flat:
        line(c, g, _along(g, tip, 0.85), stroke(col("#8d969d", alpha), 1.1 * S))
    line(c, pom, g, stroke(col(dark, alpha), 5.0 * S, skia.Paint.kButt_Cap))
    line(c, pom, g, stroke(col(flat or "#6a4422", alpha), 3.0 * S, skia.Paint.kButt_Cap))
    gw = 8 * S if kind == "xiphos" else 6 * S
    line(c, (g[0] - nx * gw, g[1] - ny * gw), (g[0] + nx * gw, g[1] + ny * gw), stroke(col(flat or BRONZE, alpha), 3.4 * S))
    c.drawCircle(pom[0], pom[1], 3.2 * S, fill(col(flat or BRONZE, alpha)))
    J["_short"] = (g, tip)


def short_points(J, st):
    """Blade segment of the backup weapon for contacts (same as draw_short)."""
    S = J["size"]
    sx, sy = J["sw_dir"]
    haf = J["haf"]
    bl = st.get("alt_blade", 50) * S
    g = (haf[0] + sx * 6 * S, haf[1] + sy * 6 * S)
    return g, (g[0] + sx * bl, g[1] + sy * bl)


# ================================================================ cloak
def cloak_points(f, who, t, n=8):
    """A red cloak hanging from the shoulders: a chain of points that lags
    behind the body (sampled from the past) and sags under gravity."""
    J = f.joints(who, t) if False else f.joints_raw(who, t)
    S = J["size"]
    fc = J["facing"]
    pts = []
    for k in range(n):
        Jk = f.joints_raw(who, t - k * 0.025)
        nx, ny = Jk["neck"]
        flut = math.sin(t * 6 + k * 0.7) * k * 0.6
        pts.append((nx - fc * (3 + k * 3.2) * S + flut * 0.3, ny - k * 11.5 * S + flut))
    return pts


def draw_cloak(c, pts, J, alpha=1.0, flat=None, color=CRIMSON):
    S = J["size"]
    fc = J["facing"]
    n = len(pts)
    left, right = [], []
    for k, (x, y) in enumerate(pts):
        w = (4 + k * 2.6) * S
        left.append((x - fc * w * 0.9, y))
        right.append((x + fc * w * 0.15, y))
    p = skia.Path()
    p.moveTo(*left[0])
    for q in left[1:]:
        p.lineTo(*q)
    # ragged hem
    for q in reversed(right):
        p.lineTo(*q)
    p.close()
    pr = fill(col(flat or color, alpha))
    pr.setPathEffect(skia.CornerPathEffect.Make(6 * S))
    c.drawPath(p, pr)
    if not flat:
        ps = stroke(col("#5e0a0e", alpha), 1.8 * S)
        ps.setPathEffect(skia.CornerPathEffect.Make(6 * S))
        c.drawPath(p, ps)
        for k in (2, 4, 6):
            if k < n:
                line(c, pts[k - 1], (left[k][0] * 0.6 + right[k][0] * 0.4, pts[k][1]),
                     stroke(col("#6e0c10", alpha * 0.6), 1.4 * S))


# ================================================================ arena
def background_arena(R, c, cx, z, dark):
    """Roman amphitheatre: sky, travertine arcades, crowd on the tiers, a
    painted podium wall, and the raked sand of the arena floor."""
    import numpy as np
    W, H, gy, s = R.W, R.H, R.gy, R.s
    sky = skia.Paint()
    sky.setShader(skia.GradientShader.MakeLinear(
        [(0, 0), (0, gy)], [col("#7fb2d8").toColor(), col("#eadfc8").toColor()]))
    c.drawRect(skia.Rect(0, 0, W, gy), sky)

    def sxw(wx, par):
        return W / 2 + (wx - cx * par) * z * par / max(par, 1e-6) * 0 + (wx - cx) * par * z

    # far side of the bowl: two storeys of arches (parallax 0.12)
    par = 0.12
    top = gy - 0.40 * H
    wall_lo = gy - 0.16 * H
    c.drawRect(skia.Rect(0, top, W, wall_lo), fill(col("#d9c7a2")))
    aw = 64 * s
    off = (-cx * par * z * s) % aw
    for storey, (y0, y1) in enumerate(((top + 0.02 * H, top + 0.105 * H), (top + 0.125 * H, top + 0.21 * H))):
        for k in range(-1, int(W / aw) + 2):
            x0 = k * aw + off
            r = aw * 0.3
            p = skia.Path()
            p.moveTo(x0 + aw * 0.2, y1)
            p.lineTo(x0 + aw * 0.2, y0 + r)
            p.arcTo(skia.Rect(x0 + aw * 0.2, y0, x0 + aw * 0.8, y0 + 2 * r), 180, 180, False)
            p.lineTo(x0 + aw * 0.8, y1)
            p.close()
            c.drawPath(p, fill(col("#5e4a36" if storey else "#4c3a2a")))
            c.drawRect(skia.Rect(x0 + aw * 0.86, y0, x0 + aw * 0.94, y1), fill(col("#c4b08a")))
        c.drawRect(skia.Rect(0, y1, W, y1 + 0.008 * H), fill(col("#bfa982")))
    c.drawRect(skia.Rect(0, top - 0.012 * H, W, top), fill(col("#bfa982")))
    # crowd on the seating tiers between the arcades and the podium
    rng = np.random.default_rng(5)
    seat0 = top + 0.215 * H
    rows = 9
    cols_ = ["#f1ece0", "#e6dcc4", "#b6492c", "#7d5a3c", "#3d5a80", "#d9a441", "#f4f1ea", "#8c3b2a"]
    c.drawRect(skia.Rect(0, seat0, W, wall_lo), fill(col("#b79e78")))
    for rr in range(rows):
        y = seat0 + (rr + 0.6) * (wall_lo - seat0) / rows
        step = (10 + rr * 0.6) * s
        o2 = (-cx * (0.14 + rr * 0.006) * z * s) % step
        n = int(W / step) + 3
        cs = rng.integers(0, len(cols_), n)
        bob = rng.uniform(0, 6.28, n)
        for k in range(n):
            x = k * step + o2 - step
            hy_ = y - 2.5 * s * abs(math.sin(R._crowd_t * 7 + bob[k])) if hasattr(R, "_crowd_t") else y
            c.drawRect(skia.Rect(x - step * 0.38, hy_, x + step * 0.38, hy_ + step * 0.9),
                       fill(col(cols_[cs[k]])))
            c.drawCircle(x, hy_ - step * 0.18, step * 0.3, fill(col("#a8754e" if k % 3 else "#7a5236")))
        c.drawRect(skia.Rect(0, y + step * 0.75, W, y + step * 0.95), fill(col("#9c8460", 0.9)))
    # podium wall: marble cap, painted panels (red ochre with frames), base
    par = 0.55
    pw0 = gy - 0.075 * H
    c.drawRect(skia.Rect(0, wall_lo, W, pw0), fill(col("#a99070")))
    c.drawRect(skia.Rect(0, pw0, W, gy), fill(col("#9b3a25")))
    c.drawRect(skia.Rect(0, pw0 - 0.009 * H, W, pw0 + 0.004 * H), fill(col("#ece3cf")))
    pan = 180 * s * z
    off = (-cx * par * z * s) % pan
    for k in range(-1, int(W / pan) + 2):
        x0 = k * pan + off
        c.drawRect(skia.Rect(x0 + pan * 0.08, pw0 + 0.014 * H, x0 + pan * 0.92, gy - 0.012 * H),
                   stroke(col("#e8c37a", 0.85), 2.4 * s))
        c.drawRect(skia.Rect(x0 - 3 * s, pw0, x0 + 3 * s, gy), fill(col("#6e2516")))
    # arena sand
    fl = skia.Paint()
    fl.setShader(skia.GradientShader.MakeLinear(
        [(0, gy), (0, H)], [col("#e0c690").toColor(), col("#c8a56a").toColor()]))
    c.drawRect(skia.Rect(0, gy, W, H), fl)
    lp = stroke(col("#b08d58", 0.45), 2 * s)
    step = 140
    k0 = int((cx - W / z) // step) - 2
    for k in range(k0, k0 + int(2 * W / z / step) + 6):
        sx = W / 2 + (k * step - cx) * z
        c.drawLine(sx, gy, W / 2 + (sx - W / 2) * 3.2, H, lp)
    for j in range(1, 6):
        yy = gy + (H - gy) * (j / 6) ** 1.6
        c.drawLine(0, yy, W, yy, stroke(col("#b08d58", 0.3), 1.5 * s))
    # pebbles / footprints in the sand (world-locked)
    k0 = int((cx - W / z) // 29) - 2
    for k in range(k0, k0 + int(2 * W / z / 29) + 4):
        wx = k * 29 + 11 * math.sin(k * 2.3)
        sx = W / 2 + (wx - cx) * z
        c.drawOval(skia.Rect(sx - 3 * z, gy + (4 + 3 * abs(math.sin(k))) * z,
                             sx + 3 * z, gy + (6 + 3 * abs(math.sin(k))) * z), fill(col("#a8854f", 0.5)))
    c.drawLine(0, gy, W, gy, stroke(col("#5a3e1c"), 3.0 * s))
    if dark > 0:
        c.drawRect(skia.Rect(0, 0, W, H), fill(col("#140c06", dark)))


def cloak_layer(R, c, who, t, J, flat):
    """The phoinikis: worn until a `cloak` event (who=, x=), then it flies
    off backwards, flutters down and lies on the sand."""
    f = R.f
    off = [(et, kw) for et, kw in f.cloaks if kw.get("who") == who]
    if not off or t < off[0][0]:
        draw_cloak(c, cloak_points(f, who, t), J, 1.0, flat)
        return
    et, kw = off[0]
    J0 = f.joints_raw(who, et)
    pts0 = cloak_points(f, who, et)
    dt = t - et
    dur = kw.get("dur", 0.9)
    u = min(1.0, dt / dur)
    vx = kw.get("vx", -J0["facing"] * 160)
    ys = [q[1] for q in pts0]
    n = len(pts0)
    out = []
    for k, (x, y) in enumerate(pts0):
        # each point drifts back, the cloth flattens as it lands
        land_x = pts0[0][0] + vx * dur + (k - n / 2) * 11 * (-J0["facing"])
        land_y = 3.0 + 9 * math.sin(math.pi * k / max(1, n - 1)) + (2 if k % 2 else 0)
        e = u * u * (3 - 2 * u)
        flut = math.sin(dt * 10 + k) * 10 * (1 - u)
        out.append((x + (land_x - x) * e + flut * 0.5, y + (land_y - y) * (u ** 1.6) + flut + 14 * math.sin(math.pi * u) * (1 - k / n)))
    draw_cloak(c, out, J0, 1.0, flat)


# ================================================================ dropped weapons
def prop_state(R, kw, t):
    """Where a loose prop is at story time t: (x, y, ang) with ang the world
    direction butt->tip in degrees, or None when not shown. Keys are
    (t, x, y, ang) or (t, "stuck", who, ang): stuck = prongs in the aspis."""
    keys = kw["keys"]
    if t < keys[0][0] or t >= kw.get("until", 1e9):
        return None
    f = R.f

    def at(k, tt):
        if k[1] == "held":
            Jh = f.joints_raw(k[2], tt)
            st_ = f.tracks[k[2]][1]
            ux_, uy_ = Jh["sw_dir"]
            mid = ((Jh["hilt0"][0] + Jh["tip"][0]) / 2, (Jh["hilt0"][1] + Jh["tip"][1]) / 2)
            return mid[0], mid[1], math.degrees(math.atan2(uy_, ux_)), False
        if k[1] == "stuck":
            JB = f.joints_raw(k[2], tt)
            (cx, cy), r = aspis_frame(JB)
            return cx, cy, k[3], True
        return k[1], k[2], k[3], False
    if t >= keys[-1][0]:
        x, y, a, st = at(keys[-1], t)
        return x, y, a, st
    for k0, k1 in zip(keys[:-1], keys[1:]):
        if k0[0] <= t < k1[0]:
            u = (t - k0[0]) / (k1[0] - k0[0])
            x0, y0, a0, s0 = at(k0, t)
            x1, y1, a1, s1 = at(k1, t)
            if s0 and not s1:
                # thrown off: ballistic arc from the shield to the ground
                h = kw.get("arc", 90)
                x = x0 + (x1 - x0) * u
                y = y0 + (y1 - y0) * u + h * 4 * u * (1 - u)
                return x, y, a0 + (a1 - a0) * u, False
            e = u * u * (3 - 2 * u) if not s0 else u
            y = y0 + (y1 - y0) * (u * u if y1 < y0 else e)
            return x0 + (x1 - x0) * e, y, a0 + (a1 - a0) * e, False
    return None


def draw_props(R, c, t, flat):
    for et, kw in R.f.props:
        s_ = prop_state(R, kw, t)
        if s_ is None:
            continue
        x, y, a, stuck = s_
        st = kw["style"]
        S = st.get("size", 1.0)
        ux, uy = math.cos(math.radians(a)), math.sin(math.radians(a))
        L = (st.get("butt", 8) + 12 + st.get("blade", 72)) * S
        if stuck:      # (x, y) is the tip, sunk a little into the bronze
            tip = (x + ux * 4 * S, y + uy * 4 * S)
        else:          # (x, y) is the middle of the shaft
            tip = (x + ux * L / 2, y + uy * L / 2)
        butt = (tip[0] - ux * L, tip[1] - uy * L)
        haf = (butt[0] + ux * st.get("butt", 8) * S, butt[1] + uy * st.get("butt", 8) * S)
        J = dict(hilt0=butt, tip=tip, haf=haf, size=S, facing=1, sw_dir=(ux, uy),
                 p=dict(alt=0, nosw=0))
        draw_polearm(c, J, st, 1.0, flat)
