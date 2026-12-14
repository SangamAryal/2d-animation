"""Secondary motion for keyframed fighters.

Keyframes say where each joint angle should go. Here every angle chases its
keyed value through a damped spring, so the body overlaps and follows through
like hand animation: the head lags and bobs, the free arm swings loose, the
weapon overshoots a little at the end of a swing and settles. Hits add a kick
to the victim's spring velocities (a flinch), on top of whatever was keyed.
"""
import math

import numpy as np

from rig import ANGLE_KEYS

RATE = 600  # simulation steps per animation second

# (natural frequency rad/s, damping ratio) per angle key
SPRINGS = {
    "T": (46, 0.62), "H": (30, 0.42),
    "uaf": (78, 0.78), "faf": (70, 0.72),
    "uab": (30, 0.48), "fab": (26, 0.42),
    "thf": (95, 0.95), "shf": (95, 0.95), "thb": (95, 0.95), "shb": (95, 0.95),
    "sw": (82, 0.55), "sw2": (76, 0.55),
}


class Smoothed:
    def __init__(self, track, end, impulses=(), springs=None, fluid=False, roots=(), drawn=False,
                 weight=None):
        # weight (style): mass, root=(wx, zx, wl, zl), land=squash gain, antic=(k, cap, lead)
        self.weight = weight or {}
        sp = dict(SPRINGS)
        sp.update(springs or {})
        self.track = track
        n = int((end + 1.0) * RATE) + 2
        self.t0 = -0.5
        ts = self.t0 + np.arange(n) / RATE
        tgt = np.zeros((n, len(ANGLE_KEYS)))
        ak = self.weight.get("antic")
        antic = (_anticipation(track, ts, *ak) if ak else _anticipation(track, ts)) if drawn else None
        breath = np.zeros(n)
        ph = (len(track.keys) % 7) * 0.9
        for i, t in enumerate(ts):
            p, _ = track.sample(t)
            tgt[i] = [p[k] for k in ANGLE_KEYS]
            if drawn and p.get("headless", 0) < 0.5 and p.get("hidden", 0) < 0.5:
                # moving hold: a drawn character never freezes dead still; it
                # breathes and sways a little (hidden under any real action)
                w_ = 2 * math.pi * 0.62 * t + ph
                b_ = math.sin(w_)
                breath[i] = b_
                for k, amp, lag in (("T", 1.6, 0.0), ("H", 2.2, 0.7), ("uab", 2.5, 1.1),
                                    ("uaf", 1.2, 0.9), ("fab", 3.0, 1.6), ("sw", 1.5, 1.2)):
                    tgt[i, ANGLE_KEYS.index(k)] += amp * math.sin(w_ - lag)
        self.breath = breath
        if antic is not None:
            tgt += antic[0]
            self._antic_x = antic[1]
        else:
            self._antic_x = None
        w = np.array([sp[k][0] for k in ANGLE_KEYS], float)
        z = np.array([sp[k][1] for k in ANGLE_KEYS], float)
        kick = np.zeros_like(tgt)
        for t, dv in impulses:
            i = int((t - self.t0) * RATE)
            if 0 <= i < n:
                for k, v in dv.items():
                    kick[i, ANGLE_KEYS.index(k)] += v
        out = np.zeros_like(tgt)
        x = tgt[0].copy()
        v = np.zeros_like(x)
        dt = 1.0 / RATE
        for i in range(n):
            v += kick[i]
            a = w * w * (tgt[i] - x) - 2 * z * w * v
            v += a * dt
            x += v * dt
            out[i] = x
        self.out = out
        self.fluid = fluid
        if fluid:
            self._root(track, ts, end, roots)
        self.grip = None
        if drawn:
            # the back hand needs a few frames to let go of / take the grip,
            # whatever the key easing says (a snap key made it teleport)
            g_t = np.array([track.sample(t)[0]["grip"] for t in ts])
            g, vg = g_t[0], 0.0
            wg = 42.0
            gs = np.zeros(n)
            for i in range(n):
                ag = wg * wg * (g_t[i] - g) - 2 * wg * vg
                vg += ag * dt
                g += vg * dt
                gs[i] = min(1.0, max(0.0, g))
            self.grip = gs

    def _root(self, track, ts, end, roots=()):
        """Fluid mode (fight 07+): the hips travel on springs too, so moves
        flow through keys in arcs instead of stopping dead at each one, and a
        squash/stretch value rides on top of them."""
        n = len(ts)
        xs = np.zeros(n)
        lift = np.zeros(n)
        sqk = np.zeros(n)
        ax_ = getattr(self, "_antic_x", None)
        for i, t in enumerate(ts):
            p, x = track.sample(t)
            xs[i] = x + (ax_[i] if ax_ is not None else 0.0)
            lift[i] = p["air"] + p["dy"]
            sqk[i] = p.get("sq", 0.0)
        dt = 1.0 / RATE
        # x: fast enough to keep snaps snappy, a little overshoot to settle
        ox, ol, osq = np.zeros(n), np.zeros(n), np.zeros(n)
        kx = np.zeros(n)
        kq = np.zeros(n)
        for t, dvx, dq in roots:     # body knockback impulses (drawn fights)
            j = int((t - self.t0) * RATE)
            if 0 <= j < n:
                kx[j] += dvx
                kq[j] -= dq
        x, vx, l, vl, q, vq = xs[0], 0.0, lift[0], 0.0, 0.0, 0.0
        wx, zx, wl, zl, wq, zq = 44.0, 0.74, 40.0, 0.80, 34.0, 0.32
        if self.weight.get("root"):
            wx, zx, wl, zl = self.weight["root"]
        land = self.weight.get("land", 1.0)
        for i in range(n):
            vx += kx[i]
            vq += kq[i]
            ax = wx * wx * (xs[i] - x) - 2 * zx * wx * vx
            vx += ax * dt
            x += vx * dt
            al = wl * wl * (lift[i] - l) - 2 * zl * wl * vl
            l_prev = l
            vl += al * dt
            l += vl * dt
            # landing: coming down fast through the ground line squashes the body
            if l_prev >= 4 > l and vl < -250:
                vq -= min(5.0 * land, land * -vl / 220.0)
            # target: keyed squash + stretch along fast travel
            spd = math.hypot(vx, vl)
            tq = sqk[i] + min(0.16, max(0.0, (spd - 500) / 9000))
            aq = wq * wq * (tq - q) - 2 * zq * wq * vq
            vq += aq * dt
            q += vq * dt
            ox[i], ol[i], osq[i] = x, l, max(-0.3, min(0.3, q))
        self.rx, self.rl, self.rsq, self.rlift = ox, ol, osq, lift

    def sample(self, t):
        p, x = self.track.sample(t)
        f = (t - self.t0) * RATE
        i = int(np.clip(np.floor(f), 0, len(self.out) - 2))
        u = min(1.0, max(0.0, f - i))
        row = self.out[i] * (1 - u) + self.out[i + 1] * u
        for k, val in zip(ANGLE_KEYS, row):
            p[k] = float(val)
        if self.grip is not None:
            p["dy"] += 1.1 * float(self.breath[i])
            p["grip"] = float(self.grip[i] * (1 - u) + self.grip[i + 1] * u)
        if self.fluid:
            def at(a):
                return float(a[i] * (1 - u) + a[i + 1] * u)
            x = at(self.rx)
            # keep the keyed split between air and dy, but use the smoothed sum
            p["dy"] += at(self.rl) - at(self.rlift)
            p["sq"] = at(self.rsq)
        return p, x


def _anticipation(track, ts, k=0.14, cap=20.0, lead=0.09):
    """Automatic anticipation for drawn fights: just before every fast
    ("snap") move, each joint eases a little the *opposite* way of where it
    is about to go, and the hips draw back before a lunge, then the snap
    whips through. Contact timing is untouched (the offset is gone before
    the move starts arriving)."""
    n = len(ts)
    out = np.zeros((n, len(ANGLE_KEYS)))
    ox = np.zeros(n)
    ks = track.keys
    for j in range(1, len(ks)):
        t0, p0, x0, _ = ks[j - 1]
        t1, p1, x1, e = ks[j]
        if e != "snap" or t1 - t0 > 0.3 or t1 - t0 < 0.03:
            continue
        dang = np.array([p1[q] - p0[q] for q in ANGLE_KEYS])
        off = np.clip(-k * dang, -cap, cap)
        offx = max(-16.0, min(16.0, -0.16 * (x1 - x0)))
        a, b, c = t0 - lead, t0 - 0.012, t0 + 0.035
        i0 = max(0, int(np.searchsorted(ts, a)))
        i1 = min(n, int(np.searchsorted(ts, c)))
        for i in range(i0, i1):
            t = ts[i]
            if t < b:
                u = (t - a) / (b - a)
            else:
                u = 1 - (t - b) / (c - b)
            u = max(0.0, min(1.0, u))
            w = u * u * (3 - 2 * u)
            out[i] += off * w
            ox[i] += offx * w
    return out, ox
