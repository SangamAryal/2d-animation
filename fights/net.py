"""The retiarius' cast net (fight 10).

A round net about 3 m across with lead weights round its rim and a drawcord
tied to the thrower's wrist. It is steered by `net` events (story time):

  E(t, "net", mode="hold")                      bundled in the back hand
  E(t, "net", mode="spin", dur=0.5)             whirled round the hand
  E(t, "net", mode="cast", dur=0.32, on="B", at="head", wrap=True)
        thrown: flies from the hand and opens; wrap=True lands over the
        target's head/arm/weapon, wrap=False falls on the ground at `x` or
        short of the target
  E(t, "net", mode="pull")                      drawcord yanked taut
  E(t, "net", mode="drop")                      slips off / cut: falls to the ground
  E(t, "net", mode="reel", dur=0.6)             pulled back along the ground into the hand
  E(t, "net", mode="gone")                      cord cut / let go: lies where it is

The cord is drawn from the thrower's back hand to the net while it is out.
"""
import math

import numpy as np
import skia

from draw import col, fill, stroke

ROPE = "#e9dcbc"
ROPE_D = "#6b5a3c"
LEAD = "#5f6266"


def _bez(p0, p1, p2, u):
    return ((1 - u) ** 2 * p0[0] + 2 * u * (1 - u) * p1[0] + u * u * p2[0],
            (1 - u) ** 2 * p0[1] + 2 * u * (1 - u) * p1[1] + u * u * p2[1])


def _smooth(u):
    u = min(1.0, max(0.0, u))
    return u * u * (3 - 2 * u)


class NetSim:
    def __init__(self, f, who, ev, end):
        self.f, self.who = f, who
        self.ev = sorted([(t, kw) for t, k, kw in ev if k == "net"], key=lambda e: e[0])
        self.end = end
        self._ground = {}

    # ------------------------------------------------------------ state
    def _event(self, t):
        cur = (-1e9, dict(mode="hold"))
        for e in self.ev:
            if e[0] <= t:
                cur = e
        return cur

    def _prev(self, t0):
        prev = (-1e9, dict(mode="hold"))
        for e in self.ev:
            if e[0] < t0:
                prev = e
        return prev

    def hand(self, t):
        J = self.f.joints_raw(self.who, t)
        return J["hab"], J

    def target_shape(self, on, at, t):
        """Outline points of what the net covers on the target."""
        J = self.f.joints_raw(on, t)
        S = J["size"]
        R = 12.5 * S
        hx, hy = J["head"]
        pts = [(hx + R * 1.9 * math.cos(a), hy + R * 1.9 * math.sin(a)) for a in np.linspace(0, 2 * math.pi, 9)[:-1]]
        pts += [J["neck"], J["sho"], J["elf"], J["haf"]]
        if at in ("arm", "weapon", "all"):
            pts += [((J["haf"][0] * 2 + J["tip"][0]) / 3, (J["haf"][1] * 2 + J["tip"][1]) / 3)]
        if J.get("aspis"):
            import ancient
            (cx, cy), r = ancient.aspis_frame(J)
            pts += [(cx + r * 0.7 * math.cos(a), cy + r * 0.7 * math.sin(a) + 6) for a in (0.6, 1.6, 2.6)]
        pts += [((J["hip"][0] + J["neck"][0]) / 2, (J["hip"][1] + J["neck"][1]) / 2)]
        return pts, J

    def ground_spot(self, t0):
        """Where a missed/dropped net lies."""
        return self._ground.get(t0)

    def state(self, t):
        """(kind, data) for drawing at story time t."""
        t0, kw = self._event(t)
        mode = kw.get("mode", "hold")
        hand, J = self.hand(t)
        if mode in ("hold", "spin"):
            ang = None
            if mode == "spin":
                ang = (t - t0) * kw.get("speed", 15.0)
            return "bundle", dict(hand=hand, J=J, ang=ang, t=t)
        if mode == "cast":
            dur = kw.get("dur", 0.32)
            u = (t - t0) / dur
            h0, J0 = self.hand(t0)
            if kw.get("wrap", True):
                pts, JB = self.target_shape(kw["on"], kw.get("at", "head"), t0 + dur)
                tgt = (sum(p[0] for p in pts) / len(pts), sum(p[1] for p in pts) / len(pts))
            else:
                tgt = (kw["x"], 6.0)
            if u < 1:
                mid = ((h0[0] + tgt[0]) / 2, max(h0[1], tgt[1]) + kw.get("arc", 70))
                c = _bez(h0, mid, tgt, _smooth(u) * 0.3 + u * 0.7)
                c2 = _bez(h0, mid, tgt, min(1, _smooth(u) * 0.3 + u * 0.7 + 0.05))
                return "fly", dict(c=c, dir=(c2[0] - c[0], c2[1] - c[1]), open=min(1.0, u * 1.6),
                                   hand=hand, J=J, u=u)
            if kw.get("wrap", True):
                pts, JB = self.target_shape(kw["on"], kw.get("at", "head"), t)
                settle = min(1.0, (t - t0 - dur) / 0.12)
                return "wrap", dict(pts=pts, J=JB, hand=hand, settle=settle, t=t, tight=False)
            return "ground", dict(x=tgt[0], hand=hand, t=t, since=t - t0 - dur)
        if mode == "pull":
            pts, JB = self.target_shape(kw.get("on", "B"), kw.get("at", "head"), t)
            return "wrap", dict(pts=pts, J=JB, hand=hand, settle=1.0, t=t, tight=True)
        if mode in ("drop", "gone"):
            x = kw.get("x")
            if x is None:
                pe = self._prev(t0)
                on = pe[1].get("on", kw.get("on", "B"))
                JB = self.f.joints_raw(on, t0)
                x = JB["neck"][0]
                kw["x"] = x
                kw["y0"] = JB["neck"][1]
            y0 = kw.get("y0", 6.0)
            fall = min(1.0, (t - t0) / 0.35)
            return "ground", dict(x=x, hand=hand if mode == "drop" else None, t=t,
                                  since=t - t0, y=y0 * (1 - fall * fall), falling=fall < 1)
        if mode == "reel":
            dur = kw.get("dur", 0.6)
            u = _smooth((t - t0) / dur)
            x0 = kw.get("x0")
            if x0 is None:
                pe = self._prev(t0)
                x0 = pe[1].get("x", hand[0] + 200)
                kw["x0"] = x0
            if u >= 1:
                return "bundle", dict(hand=hand, J=J, ang=None, t=t)
            x = x0 + (hand[0] - x0) * u
            if u > 0.75:
                k = (u - 0.75) / 0.25
                return "fly", dict(c=(x, 6 + (hand[1] - 6) * k), dir=(hand[0] - x, 1), open=1 - k,
                                   hand=hand, J=J, u=1)
            return "ground", dict(x=x, hand=hand, t=t, since=1.0, y=0.0)
        return "bundle", dict(hand=hand, J=J, ang=None, t=t)

    # ------------------------------------------------------------ drawing
    def draw(self, c, t, flat=None):
        kind, D = self.state(t)
        if kind == "bundle":
            self._bundle(c, D, flat)
            return
        if D.get("hand") is not None:
            self._cord(c, D, kind, flat)
        if kind == "fly":
            self._fly(c, D, flat)
        elif kind == "wrap":
            self._wrap(c, D, flat)
        elif kind == "ground":
            self._ground_draw(c, D, flat)

    def _mesh(self, c, path, cell, ang, flat, alpha=1.0):
        c.save()
        c.clipPath(path, skia.ClipOp.kIntersect, True)
        c.drawPath(path, fill(col(flat or ROPE, 0.16 * alpha)))
        b = path.computeTightBounds()
        cx, cy = b.centerX(), b.centerY()
        Rm = max(b.width(), b.height())
        p = stroke(col(flat or ROPE, 0.95 * alpha), 1.5)
        for fam in (ang + 45, ang - 45):
            ux, uy = math.cos(math.radians(fam)), math.sin(math.radians(fam))
            nx, ny = -uy, ux
            k = -Rm
            while k <= Rm:
                c.drawLine(cx + nx * k - ux * Rm, cy + ny * k - uy * Rm,
                           cx + nx * k + ux * Rm, cy + ny * k + uy * Rm, p)
                k += cell
        c.restore()
        c.drawPath(path, stroke(col(flat or ROPE_D, alpha), 2.6))
        c.drawPath(path, stroke(col(flat or ROPE, alpha), 1.4))

    def _weights(self, c, pts, flat, r=2.6):
        for q in pts:
            c.drawCircle(q[0], q[1], r, fill(col(flat or LEAD)))
            c.drawCircle(q[0], q[1], r, stroke(col(flat or "#2a2c30"), 1.0))

    def _bundle(self, c, D, flat):
        """Gathered net hanging from the hand (lags behind the motion)."""
        hand, t = D["hand"], D["t"]
        f = self.f
        if D.get("ang") is not None:
            a = D["ang"]
            L = 38
            end = (hand[0] + math.cos(a) * L, hand[1] + math.sin(a) * L * 0.6 + 6)
        else:
            hp, _ = self.hand(t - 0.07)
            vx, vy = hand[0] - hp[0], hand[1] - hp[1]
            sw = math.sin(t * 4.0) * 3
            end = (hand[0] - vx * 0.9 + sw, hand[1] - 40 - vy * 0.6)
        dx, dy = end[0] - hand[0], end[1] - hand[1]
        L = max(1e-6, math.hypot(dx, dy))
        ux, uy = dx / L, dy / L
        nx, ny = -uy, ux
        p = skia.Path()
        p.moveTo(hand[0] - nx * 3, hand[1] - ny * 3)
        m1 = (hand[0] + ux * L * 0.55, hand[1] + uy * L * 0.55)
        p.quadTo(m1[0] - nx * 15, m1[1] - ny * 15, end[0] - nx * 10, end[1] - ny * 10)
        p.quadTo(end[0] + ux * 7, end[1] + uy * 7, end[0] + nx * 10, end[1] + ny * 10)
        p.quadTo(m1[0] + nx * 15, m1[1] + ny * 15, hand[0] + nx * 3, hand[1] + ny * 3)
        p.close()
        self._mesh(c, p, 6.0, math.degrees(math.atan2(uy, ux)), flat)
        self._weights(c, [(end[0] + nx * k * 4 + ux * 3, end[1] + ny * k * 4 + uy * 3) for k in (-2, -1, 0, 1, 2)], flat, 2.2)

    def _cord(self, c, D, kind, flat):
        hand = D["hand"]
        if kind == "fly":
            tgt = D["c"]
        elif kind == "wrap":
            pts = D["pts"]
            tgt = min(pts, key=lambda q: math.dist(q, hand))
        else:
            tgt = (D["x"], D.get("y", 0.0) + 3)
        tight = kind == "wrap" and D.get("tight")
        sag = 0 if tight else 18 + 0.06 * abs(tgt[0] - hand[0])
        mid = ((hand[0] + tgt[0]) / 2, min(hand[1], tgt[1]) - sag)
        if kind == "ground":
            mid = ((hand[0] + tgt[0]) / 2, max(1.0, min(hand[1], tgt[1]) * 0.3))
        p = skia.Path()
        p.moveTo(*hand)
        p.quadTo(mid[0], mid[1], tgt[0], tgt[1])
        c.drawPath(p, stroke(col(flat or ROPE_D), 2.6 if tight else 2.2))
        c.drawPath(p, stroke(col(flat or ROPE), 1.2))

    def _fly(self, c, D, flat):
        """Opening in the air: a widening dome, leading edge first."""
        cx, cy = D["c"]
        dx, dy = D["dir"]
        L = max(1e-6, math.hypot(dx, dy))
        ux, uy = dx / L, dy / L
        nx, ny = -uy, ux
        o = D["open"]
        r_along = 14 + 22 * o
        r_across = 12 + 50 * o
        p = skia.Path()
        pts = []
        for k in range(17):
            a = math.pi * 2 * k / 16
            # the leading side is round, the trailing side bulges back (drag)
            ca, sa = math.cos(a), math.sin(a)
            drag = 1.0 if ca > 0 else 1.0 + 0.6 * o * abs(sa)
            pts.append((cx + ux * ca * r_along * drag + nx * sa * r_across,
                        cy + uy * ca * r_along * drag + ny * sa * r_across))
        p.moveTo(*pts[0])
        for q in pts[1:]:
            p.lineTo(*q)
        p.close()
        pf = skia.Paint(AntiAlias=True)
        self._mesh(c, p, 7.0, math.degrees(math.atan2(uy, ux)), flat)
        self._weights(c, pts[::2], flat)

    def _wrap(self, c, D, flat):
        """Draped over the target: the hull of the covered parts, sagging
        under the lead weights."""
        pts = D["pts"]
        hull = _hull(pts)
        cx = sum(q[0] for q in hull) / len(hull)
        cy = sum(q[1] for q in hull) / len(hull)
        s = D["settle"]
        grow = 1.12 + 0.25 * (1 - s)
        out = []
        for q in hull:
            x = cx + (q[0] - cx) * grow
            y = cy + (q[1] - cy) * grow
            if y < cy:
                y -= 10 * s           # hangs below what it covers
            out.append((x, y))
        p = skia.Path()
        p.moveTo(*out[0])
        for q in out[1:]:
            p.lineTo(*q)
        p.close()
        pe = skia.CornerPathEffect.Make(10)
        path2 = skia.Path()
        pe.filterPath(path2, p, skia.StrokeRec(skia.StrokeRec.kHairline_InitStyle), None)
        self._mesh(c, path2 if not path2.isEmpty() else p, 6.5, 30.0, flat)
        low = sorted(out, key=lambda q: q[1])[:6]
        wob = math.sin(D["t"] * 9) * 2 * (1 - s)
        self._weights(c, [(q[0] + wob, q[1] - 3) for q in low], flat)

    def _ground_draw(self, c, D, flat):
        x, y = D["x"], D.get("y", 0.0)
        w = 62
        h = 7 + (10 if D.get("falling") else 0)
        p = skia.Path()
        p.moveTo(x - w, y + 1)
        p.quadTo(x - w * 0.5, y + h * 1.5, x, y + h)
        p.quadTo(x + w * 0.5, y + h * 1.4, x + w, y + 1)
        p.close()
        self._mesh(c, p, 6.0, 0.0, flat)
        self._weights(c, [(x + w * k / 4, y + 2) for k in range(-4, 5)], flat, 2.4)


def _hull(pts):
    pts = sorted(set((round(p[0], 3), round(p[1], 3)) for p in pts))
    if len(pts) <= 2:
        return pts

    def cross(o, a, b):
        return (a[0] - o[0]) * (b[1] - o[1]) - (a[1] - o[1]) * (b[0] - o[0])
    lo, up = [], []
    for p in pts:
        while len(lo) >= 2 and cross(lo[-2], lo[-1], p) <= 0:
            lo.pop()
        lo.append(p)
    for p in reversed(pts):
        while len(up) >= 2 and cross(up[-2], up[-1], p) <= 0:
            up.pop()
        up.append(p)
    return lo[:-1] + up[:-1]
