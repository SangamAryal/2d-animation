"""Secondary motion: cloth and hair that hang, swing and react (fight 11 v3+).

Each piece is a short Verlet rope pinned to a point on the body. It has
weight (gravity), inertia (it lags behind fast moves and whips past at the
end of them), air drag, a light breeze, and a little stiffness that keeps
cloth from hanging like string. The rope steps in *story* time, so it holds
still during hit-stops and freeze-frames and drifts slowly in slow-motion.

A style opts in with `cloth=[...]`, a list of piece specs:
  dict(kind="hood"|"sash"|"braid"|"cape", n=segments, seg=length, ...)
The renderer draws the pieces behind the fighter (`draw_back`), and the
ninja's hood tails replace the old procedural scarf tails.
"""
import math

import numpy as np
import skia

from rig import R_HEAD
from draw import col, fill, stroke, polyline

G = 1100.0          # world units / s^2 (a 1.8 m figure is ~200 units tall)
SUB = 4             # sub-steps per video frame


def _d(a):
    r = math.radians(a)
    return math.sin(r), math.cos(r)


def _head_P(J, style):
    hx, hy = J["head"]
    S = J["size"]
    R = R_HEAD * S * style.get("head", 1.0)
    p = J["p"]
    a = p["H"] + p.get("rot", 0)
    ux, uy = _d(a)
    ux *= J["facing"]
    rx, ry = _d(a + 90)
    rx *= J["facing"]

    def P(fwd, up):
        return (hx + rx * fwd * R + ux * up * R, hy + ry * fwd * R + uy * up * R)
    return P


def _torso_P(J):
    hx, hy = J["hip"]
    nx, ny = J["neck"]
    L = max(1e-6, math.hypot(nx - hx, ny - hy))
    ux, uy = (nx - hx) / L, (ny - hy) / L
    rx, ry = uy * J["facing"], -ux * J["facing"]     # forward

    def P(a, b):    # a up the spine from the hip, b forward
        return (hx + ux * a + rx * b, hy + uy * a + ry * b)
    return P, L


def anchor(J, style, spec):
    S = J["size"]
    k = spec["kind"]
    if k == "hood":
        return _head_P(J, style)(-0.98, 0.2)
    if k == "braid":
        return _head_P(J, style)(-1.15, -0.6)
    P, L = _torso_P(J)
    if k == "sash":
        return P(5 * S, -9.5 * S)
    if k == "cape":
        return P(L - 3 * S, -15 * S)
    raise ValueError(k)


class Rope:
    def __init__(self, spec, S):
        self.spec = spec
        self.n = spec["n"]
        self.seg = spec["seg"] * S
        self.stiff = spec.get("stiff", 0.08)      # pull toward the rest direction
        self.drag = spec.get("drag", 2.2)         # air drag (1/s)
        self.rest = spec.get("rest", (-0.75, -0.65))   # (back, up) rest direction, body frame
        self.P = None
        self.Q = None

    def reset(self, a, back):
        rx, ry = self.rest
        dx, dy = rx * back, ry
        L = math.hypot(dx, dy)
        dx, dy = dx / L, dy / L
        self.P = np.array([(a[0] + dx * self.seg * i, a[1] + dy * self.seg * i) for i in range(self.n + 1)])
        self.Q = self.P.copy()

    def step(self, a, facing, dt, t, wind):
        if self.P is None:
            self.reset(a, facing)
        if dt <= 0:
            return
        P, Q = self.P, self.Q
        vel = (P - Q) * max(0.0, 1 - self.drag * dt)
        acc = np.zeros_like(P)
        acc[:, 1] -= G
        # breeze off the fjord: gusting, stronger toward the free end
        gust = wind * (0.6 + 0.4 * math.sin(t * 1.7) + 0.25 * math.sin(t * 5.3 + 1.1))
        acc[:, 0] += gust * np.linspace(0.2, 1.0, len(P))
        Q[:] = P
        P += vel + acc * dt * dt
        P[0] = a
        rx, ry = self.rest
        rdx, rdy = rx * facing, ry
        rl = math.hypot(rdx, rdy)
        rdx, rdy = rdx / rl, rdy / rl
        for _ in range(3):
            for i in range(1, len(P)):
                # a little body: lean toward the rest shape
                tx = P[i - 1][0] + rdx * self.seg
                ty = P[i - 1][1] + rdy * self.seg
                P[i][0] += (tx - P[i][0]) * self.stiff
                P[i][1] += (ty - P[i][1]) * self.stiff
                # fixed segment length
                dx, dy = P[i][0] - P[i - 1][0], P[i][1] - P[i - 1][1]
                L = max(1e-6, math.hypot(dx, dy))
                k = (L - self.seg) / L
                if i == 1:
                    P[i][0] -= dx * k
                    P[i][1] -= dy * k
                else:
                    P[i][0] -= dx * k * 0.5
                    P[i][1] -= dy * k * 0.5
                    P[i - 1][0] += dx * k * 0.5
                    P[i - 1][1] += dy * k * 0.5
            P[0] = a
            np.maximum(P[:, 1], 1.0, out=P[:, 1])     # lies on the snow, never under it


class ClothSet:
    """Simulates every cloth piece of every fighter over the whole video."""

    def __init__(self, R):
        self.R = R
        f = R.f
        self.out = {}     # who -> list (per frame) of list of point arrays
        wind = -120.0 if f.theme == "fjord" else 0.0
        for who in f.ids:
            st = f.tracks[who][1]
            specs = st.get("cloth") or []
            if not specs:
                continue
            S = st.get("size", 1.0)
            ropes = [Rope(sp, S) for sp in specs]
            frames = []
            t_prev = R.frames[0]
            for t in R.frames:
                dt_all = max(0.0, t - t_prev)
                for k in range(SUB):
                    tt = t_prev + dt_all * (k + 1) / SUB
                    J = f.joints(who, tt)
                    for r in ropes:
                        r.step(anchor(J, st, r.spec), J["facing"], dt_all / SUB, tt, wind)
                t_prev = t
                frames.append([r.P.copy() for r in ropes])
            self.out[who] = (specs, frames)

    def pieces(self, who, i):
        if who not in self.out:
            return []
        specs, frames = self.out[who]
        i = max(0, min(len(frames) - 1, i))
        return list(zip(specs, frames[i]))


def hood_tails(R, who, i):
    """The ninja's two hood tails, in the (pts_a, pts_b) form draw_fighter takes."""
    ps = [P for sp, P in R.cloth.pieces(who, i) if sp["kind"] == "hood"]
    if len(ps) < 2:
        return None
    return [tuple(q) for q in ps[0]], [tuple(q) for q in ps[1]]


def draw_back(R, c, who, i, J, style, flat):
    """Cloth behind the body: sash tails, the pelt cape, the braid."""
    S = J["size"]
    headless = J["p"].get("headless", 0) > 0.5
    for sp, P in R.cloth.pieces(who, i):
        k = sp["kind"]
        pts = [tuple(q) for q in P]
        color = flat or sp.get("color", "#9e1d2a")
        if k == "sash":
            polyline(c, pts, stroke(col(color), sp.get("w", 3.0) * S))
        elif k == "braid":
            if headless:
                continue
            polyline(c, pts, stroke(col(flat or "#1a1410"), (sp.get("w", 4.0) + 1.6) * S))
            polyline(c, pts, stroke(col(color), sp.get("w", 4.0) * S))
            if not flat:     # plaits and a ring at the end
                for j in range(1, len(pts) - 1):
                    c.drawCircle(pts[j][0], pts[j][1], 1.0 * S, fill(col("#8a4a1a")))
                q = pts[-2]
                c.drawCircle(q[0], q[1], 2.2 * S, fill(col("#d8dde2")))
        elif k == "cape":
            # tapered ribbon of fur, shaggy at the bottom
            w0, w1 = sp.get("w0", 13.0) * S, sp.get("w1", 7.0) * S
            left, right = [], []
            for j, q in enumerate(pts):
                a = pts[max(0, j - 1)]
                b = pts[min(len(pts) - 1, j + 1)]
                dx, dy = b[0] - a[0], b[1] - a[1]
                L = max(1e-6, math.hypot(dx, dy))
                nx, ny = -dy / L, dx / L
                w = (w0 + (w1 - w0) * j / (len(pts) - 1)) / 2
                left.append((q[0] + nx * w, q[1] + ny * w))
                right.append((q[0] - nx * w, q[1] - ny * w))
            p = skia.Path()
            p.moveTo(*left[0])
            for q in left[1:]:
                p.lineTo(*q)
            # shaggy hem
            e0, e1 = left[-1], right[-1]
            for m in range(1, 4):
                u = m / 4
                mx, my = e0[0] + (e1[0] - e0[0]) * u, e0[1] + (e1[1] - e0[1]) * u
                dx, dy = pts[-1][0] - pts[-2][0], pts[-1][1] - pts[-2][1]
                L = max(1e-6, math.hypot(dx, dy))
                p.lineTo(mx + dx / L * (4 if m % 2 else 0) * S, my + dy / L * (4 if m % 2 else 0) * S)
            for q in reversed(right):
                p.lineTo(*q)
            p.close()
            c.drawPath(p, fill(col(color)))
            if not flat:
                c.drawPath(p, stroke(col("#1a1410"), 1.8 * S))
                for j in range(1, len(pts) - 1, 2):
                    q = pts[j]
                    c.drawLine(q[0], q[1], q[0] + 3 * S, q[1] - 5 * S, stroke(col("#3e2a1a"), 1.4 * S))
