"""Render a stick-figure sword fight to MP4.

python3 fights/render.py OUT.mp4 [--fight power|patience] [--wide] [--scale 0.5]
                                 [--stills DIR --still-times 1.0,2.5]
"""
import argparse
import importlib
import math
import os
import subprocess
import sys
import tempfile
import wave

import numpy as np
import skia

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import audio  # noqa: E402
import elements  # noqa: E402
import powers  # noqa: E402
from draw import col, draw_fighter, draw_helm, draw_shield, draw_spear_head, fill, shield_frame, stroke, polyline  # noqa: E402
from rig import R_HEAD, solve  # noqa: E402
from draw import scythe_points  # noqa: E402

FPS = 60
FONT_DIR = "/usr/share/fonts/opentype/inter/"
FIGHTS = {"fjord": "choreo_fjord", "fjord2": "choreo_fjord2", "fjord3": "choreo_fjord3", "fjordlook": "choreo_fjord_look", "arena": "choreo_arena", "arenalook": "choreo_arena_look", "cliff": "choreo_cliff", "ambush": "choreo_ambush", "spear": "choreo_spear", "patience": "choreo", "power": "choreo_power", "fire": "choreo_fire", "time": "choreo_time", "knight": "choreo_knight", "knightwin": "choreo_knight_win", "scythe": "choreo_scythe", "chain": "choreo_chain", "chain2": "choreo_chain2"}


def typeface(weight="ExtraBold"):
    path = os.path.join(FONT_DIR, f"Inter-{weight}.otf")
    if os.path.exists(path):
        return skia.Typeface.MakeFromFile(path)
    return skia.Typeface("DejaVu Sans", skia.FontStyle.Bold())


# ------------------------------------------------------------ time map
def build_timemap(ev, end):
    stops = sorted((t, kw["dur"]) for t, k, kw in ev if k in ("hitstop", "freezeframe"))
    slows = [(kw["a0"], kw["a1"], kw["rate"]) for t, k, kw in ev if k == "slowmo"]
    frames = []
    t = 0.0
    si = 0
    while t <= end:
        frames.append(t)
        rate = 1.0
        for a0, a1, r in slows:
            if a0 <= t < a1:
                rate = r
        nt = t + rate / FPS
        while si < len(stops) and stops[si][0] < t:
            si += 1
        if si < len(stops) and nt >= stops[si][0]:
            h, dur = stops[si]
            frames.append(h)
            frames.extend([h] * max(0, int(round(dur * FPS)) - 1))
            si += 1
            t = h + rate / FPS * 0.5
            continue
        t = nt
    return np.array(frames)


def video_time(frames, ta):
    idx = np.searchsorted(frames, ta - 1e-9)
    return min(idx, len(frames) - 1) / FPS


def clamp_chain(pts, seg):
    """Keep a rope's segments at most seg long (stops tails stretching)."""
    out = [pts[0]]
    for q in pts[1:]:
        px, py = out[-1]
        dx, dy = q[0] - px, q[1] - py
        L = math.hypot(dx, dy)
        if L > seg:
            dx, dy = dx / L * seg, dy / L * seg
        out.append((px + dx, py + dy))
    return out


def seg_closest(p1, q1, p2, q2):
    """Midpoint of the closest points between two segments."""
    p1, q1, p2, q2 = map(np.array, (p1, q1, p2, q2))
    d1, d2, r = q1 - p1, q2 - p2, p1 - p2
    a, e, f = d1 @ d1, d2 @ d2, d2 @ r
    c = d1 @ r
    b = d1 @ d2
    den = a * e - b * b
    s = np.clip((b * f - c * e) / den, 0, 1) if den > 1e-9 else 0.0
    t = np.clip((b * s + f) / e, 0, 1)
    s = np.clip((b * t - c) / a, 0, 1)
    c1, c2 = p1 + d1 * s, p2 + d2 * t
    return tuple((c1 + c2) / 2)


DRAG_DT = 1 / 120
# bones that bend with drag: (root, end, strength)
DRAG_BONES = (("sho", "elf", 1.0), ("elf", "haf", 1.0), ("sho", "elb", 1.1), ("elb", "hab", 1.2),
              ("hip", "knf", 0.55), ("knf", "ftf", 0.6), ("hip", "knb", 0.55), ("knb", "ftb", 0.6),
              ("hip", "neck", 0.45))


def drag_bows(J, Jp):
    """Hand-drawn drag: a bone sweeping fast bows backward against its motion
    (the middle of a limb trails its end, like a whip or a brush stroke), so
    fast limbs read as curves instead of rigid sticks. Returns the offset of
    each bone's Bezier control point from the bone's midpoint."""
    out = {}
    S = J["size"]
    if J["p"].get("hidden"):
        return out
    for a, b, k in DRAG_BONES:
        ax, ay = J[a]
        bx, by = J[b]
        L = math.hypot(bx - ax, by - ay)
        if L < 1e-3:
            continue
        # velocity of the bone end relative to its root (units / s)
        vx = ((bx - ax) - (Jp[b][0] - Jp[a][0])) / DRAG_DT
        vy = ((by - ay) - (Jp[b][1] - Jp[a][1])) / DRAG_DT
        nx, ny = -(by - ay) / L, (bx - ax) / L
        vp = vx * nx + vy * ny
        off = -vp * 0.006 * k
        cap = 0.22 * L
        off = cap * math.tanh(off / cap)
        if abs(off) > 0.3 * S:
            out[(a, b)] = (nx * off, ny * off)
    return out


class Fight:
    def __init__(self, name, classic=False):
        mod = importlib.import_module(FIGHTS[name])
        import inspect
        d = mod.build(drawn=not classic) if "drawn" in inspect.signature(mod.build).parameters \
            else mod.build()
        # drawn=True: hand-drawn mechanics + line layer (rig.solve_drawn,
        # turns, body knockback, curved/dragging limbs, ribbon smears).
        # classic=True renders the same fight without it (A/B comparisons).
        self.drawn = d.get("drawn", False) and not classic
        self.fighters = d["fighters"]       # [(id, track, style)], draw order
        self.ev = d["events"]
        self.end = d["end"]
        self.title = d["title"]
        # health bars are off for all fights (Sangam, 2026-11-22); show_hp=True brings them back
        self.hp = d.get("hp", []) if d.get("show_hp") else []
        self.theme = d.get("theme", "day")
        self.terrain = d.get("terrain")     # cliff edge, tree, boulder (terrain.py)
        self.scene = d.get("scene") or {}   # norse.py: palisade wall the ninja runs up
        self.springy = d.get("springy", False)
        self.red_hits = d.get("red_hits", False)   # dark red impact frames on cuts
        self.fluid = d.get("fluid", False)
        # contact solver keeps clash points clear of the hands (blade on blade)
        self.clear_hands = d.get("clear_hands", 0)
        self.cam_pad = d.get("cam_pad")         # base framing margin (smaller = tighter)
        self.title_out = d.get("title_out", False)   # fade the header title after FIGHT!
        self.feet = {}
        self.tracks = {i: (tr, st) for i, tr, st in self.fighters}
        self.ids = [i for i, _, _ in self.fighters]
        self.smooth = {}
        if d.get("springy"):
            imp = {i: [] for i in self.ids}
            for t, k, kw in self.ev:
                v = kw.get("v", 1.0) * (1.6 if kw.get("big") else 1.0)
                if k in ("hit", "dmg"):
                    on = kw.get("on") or kw.get("who") or self.other(kw["by"])
                    imp[on].append((t, dict(T=-650 * v, H=-1500 * v, uab=-900 * v,
                                            fab=-1200 * v)))
                elif k in ("armor", "shieldhit"):
                    on = kw.get("on") or self.other(kw["by"])
                    s_ = 0.55 if k == "armor" else 0.4
                    imp[on].append((t, dict(T=-650 * v * s_, H=-1500 * v * s_, uab=-600 * v * s_)))
                    imp[kw["by"]].append((t, dict(T=-200 * v, sw=-600 * v, uaf=-300 * v)))
                elif k == "clash":
                    for i in self.pair(k, kw):
                        imp[i].append((t, dict(T=-260 * v, H=-700 * v, sw=-500 * v,
                                               uab=-500 * v)))
                elif k == "flinch":
                    imp[kw["who"]].append((t, dict(T=-500 * v, H=-1200 * v)))
            import motion
            roots = {i: [] for i in self.ids}
            if self.drawn:
                # hits shove the whole body back (not only the limbs), with a squash
                for t, k, kw in self.ev:
                    if k not in ("hit", "dmg", "clash"):
                        continue
                    v = kw.get("v", 1.0) * (1.5 if kw.get("big") else 1.0)
                    if k == "clash":
                        for i in self.pair(k, kw):
                            roots[i].append((t, -self.tracks[i][0].facing(t) * 380 * v, 0.6 * v))
                        continue
                    on = kw.get("on") or kw.get("who") or self.other(kw["by"])
                    if k == "dmg" and kw.get("amt", 0) >= 100:
                        continue
                    m_ = self.tracks[on][1].get("weight", {}).get("mass", 1.0)
                    roots[on].append((t, -self.tracks[on][0].facing(t) * 900 * v / m_, 1.6 * v / m_ ** 0.5))
            for i, tr, st in self.fighters:
                self.smooth[i] = motion.Smoothed(tr, self.end, imp[i], st.get("springs"),
                                                 fluid=self.fluid, roots=roots[i],
                                                 drawn=self.drawn, weight=st.get("weight"))
        self.corr, self._anch = {}, {}
        if self.drawn:
            import contact
            self.contact_report = contact.solve_contacts(self)
        self.loose, self.chain = {}, None
        if any(k == "loose" for _, k, _ in self.ev):
            import chain
            for t, k, kw in self.ev:
                if k == "loose":
                    self.loose[kw["id"]] = chain.LooseSword(self, dict(kw, t0=t))
        if any(st.get("sword") == "sickle" for _, _, st in self.fighters):
            import chain
            who = [i for i, _, st in self.fighters if st.get("sword") == "sickle"][0]
            self.chain_who = who
            self.chain = chain.ChainSim(self, who, self.ev, self.end)
            for t, k, kw in self.ev:
                if kw.get("at_weight"):
                    kw["contact"] = self.chain.weight(t)
                elif kw.get("at_sickle"):
                    K = self.chain.sickle(t)
                    kw["contact"] = ((K["tip"][0] + K["blade_end"][0]) / 2, (K["tip"][1] + K["blade_end"][1]) / 2)
                elif kw.get("at_loose") is not None:
                    ls = self.loose[kw["at_loose"]]
                    kw["contact"] = ls.D if ls.kind == "throw" else ls.points(t)["mid"]
        self.net = None
        if any(k == "net" for _, k, _ in self.ev):
            import net
            who = [i for i, _, st in self.fighters if st.get("kit") == "retiarius"][0]
            self.net = net.NetSim(self, who, self.ev, self.end)
        self.cloaks = [(t, kw) for t, k, kw in self.ev if k == "cloak"]
        self.props = [(t, kw) for t, k, kw in self.ev if k == "prop"]
        for t_, k_, kw_ in self.ev:
            if k_ == "prop_end":
                for _, pk in self.props:
                    if pk["id"] == kw_["id"]:
                        pk["until"] = t_
        if self.fluid:
            import feet
            for i, tr, st in self.fighters:
                self.feet[i] = feet.Planter(lambda t, i=i: self.joints_raw(i, t), self.end,
                                            st.get("size", 1.0), drawn=self.drawn)

    def joints_raw(self, who, t):
        tr, st = self.tracks[who]
        p, x = (self.smooth[who] if who in self.smooth else tr).sample(t)
        an = self._anch.get(who)
        if an:
            dsw, dx = self.corr[who].at(t, an)
            p["sw"] += dsw
            if st.get("twin"):
                p["sw2"] += dsw
            x += dx
        alt = p.get("alt", 0) > 0.5
        J = solve(p, x, tr.facing_smooth(t) if self.drawn else tr.facing(t),
                  size=st.get("size", 1.0),
                  blade=st.get("alt_blade", 50) if alt else st.get("blade", 72),
                  grip_off=st.get("alt_grip", 9.0) if alt else st.get("grip_off", 9.0),
                  butt=8.0 if alt else st.get("butt", 8.0), drawn=self.drawn)
        if st.get("shield") == "aspis":
            J["aspis"] = True
        if st.get("sword") == "scythe":
            scythe_points(J, st)
        elif st.get("sword") == "sickle":
            import chain
            chain.sickle_points(J, st)
        if st.get("twin"):
            import chain
            chain.twin_points(J, st)
        return J

    def joints(self, who, t):
        J = self.joints_raw(who, t)
        if who in self.feet:
            self.feet[who].apply(J, t)
        if self.drawn:
            Jp = self.joints_raw(who, t - DRAG_DT)
            if who in self.feet:
                self.feet[who].apply(Jp, t - DRAG_DT)
            J["bow"] = drag_bows(J, Jp)
        return J

    def pair(self, k, kw):
        import contact
        return contact.pair(self, k, kw)

    def other(self, who):
        return [i for i in self.ids if i != who][0]


# ------------------------------------------------------------ renderer
class Renderer:
    def __init__(self, fight="power", wide=False, scale=1.0, classic=False):
        self.wide = wide
        self.W, self.H = (1920, 1080) if wide else (1080, 1920)
        self.W, self.H = int(self.W * scale), int(self.H * scale)
        self.s = scale
        self.gy = self.H * (0.80 if wide else 0.62)
        self.f = Fight(fight, classic=classic)
        self.frames = build_timemap(self.f.ev, self.f.end)
        self.n = len(self.frames)
        self.font_big = skia.Font(typeface("ExtraBold"), 96 * scale)
        self.font_mid = skia.Font(typeface("ExtraBold"), 64 * scale)
        self.font_small = skia.Font(typeface("Bold"), 30 * scale)
        self.prepare_events()
        import terrain
        terrain.init(self)
        self.prepare_camera()

    # ---------------------------------------------------- events
    def prepare_events(self):
        f = self.f
        self.fx = []
        self.cues = []
        self.iai_vt = None
        self.slow_vt = None
        self.focus = []
        self.framing = []    # (vt, [ids]): from vt on the camera frames only these fighters
        self.win = None
        self.breaks = []
        self.blood = []      # (vt, pt, dir, n, seed)
        self.wounds = {}     # who -> [(vt, u, ang, len)]
        self.damage = []     # (vt, who, amt)
        self.craters = []    # (vt, x, size, seed)
        self.decaps = []     # (t, who, J_victim, J_attacker)
        self.banners = []    # (vt, text)
        self.shield_breaks = []  # (t, who, J, push dir)
        self.slows = []      # every slow-motion window (vt0, vt1): the camera leans in
        self.freezes = []    # freeze-frames (vt0, vt1, kw)
        self.camev = []      # camera framing windows (vt0, vt1, kw)
        self.hp = f.hp
        self.el = []         # elemental effects (elements.py)
        self.el_marks = {}
        powers.init(self)
        for t, k, kw in f.ev:
            vt = video_time(self.frames, t)
            seed = len(self.fx)
            if elements.prepare(self, t, vt, k, kw) or powers.prepare(self, t, vt, k, kw):
                continue
            if k == "clash":
                a, b = (f.joints(w, t) for w in f.pair(k, kw))
                pt = kw.get("contact") or (self.weapon_contact(t, kw) if f.drawn else
                                           seg_closest(a["w0"], a["tip"], b["w0"], b["tip"]))
                self.fx.append((vt, k, dict(kw, pt=pt, seed=seed)))
            elif k == "hit":
                A = f.joints(kw["by"], t)
                if kw.get("limb"):
                    a_, b_, u_ = kw["limb"]
                    Bv = f.joints(kw.get("on") or f.other(kw["by"]), t)
                    pt = (Bv[a_][0] + (Bv[b_][0] - Bv[a_][0]) * u_,
                          Bv[a_][1] + (Bv[b_][1] - Bv[a_][1]) * u_)
                elif kw.get("contact"):
                    pt = kw["contact"]
                elif kw.get("part") in A:
                    pt = A[kw["part"]]
                else:
                    B = f.joints(kw["on"], t)
                    pt = seg_closest(A["guard"], A["tip"], B["hip"], B["neck"])
                self.fx.append((vt, k, dict(kw, pt=pt, seed=seed)))
                on = kw.get("on") or f.other(kw["by"])
                B = f.joints(on, t)
                dirx = 1.0 if B["hip"][0] > A["hip"][0] else -1.0
                blunt = f.drawn and kw.get("part") in ("ftf", "ftb", "haf", "hab", "hilt0", "chain")
                if not blunt:   # kicks, punches and butt strikes don't cut
                    self.add_wound(vt, on, B, pt, seed, kw.get("limb"))
                    self.blood.append((vt, pt, dirx, kw.get("blood", 16 if kw.get("big") else 11), seed))
                self.damage.append((vt, on, kw.get("dmg", 0)))
            elif k in ("armor", "shieldhit", "shieldbreak"):
                A = f.joints(kw["by"], t)
                on = kw.get("on") or f.other(kw["by"])
                B = f.joints(on, t)
                if kw.get("contact") is not None:
                    pt = kw["contact"]
                elif k == "armor":
                    pt = seg_closest(A["guard"], A["tip"], B["hip"], B["neck"])
                elif B.get("aspis"):
                    import ancient
                    (cx_, cy_), rr_ = ancient.aspis_frame(B)
                    tp_ = A["tip"]
                    dd_ = math.hypot(tp_[0] - cx_, tp_[1] - cy_)
                    pt = tp_ if dd_ <= rr_ else (cx_ + (tp_[0] - cx_) / dd_ * rr_, cy_ + (tp_[1] - cy_) / dd_ * rr_)
                    kw["gap"] = max(0.0, dd_ - rr_)
                else:
                    pt = shield_frame(B)[0]
                self.fx.append((vt, "clash", dict(kw, pt=pt, seed=seed,
                                                  big=kw.get("big", k == "shieldbreak"))))
                if k == "shieldbreak":
                    self.shield_breaks.append((t, on, B, 1.0 if A["hip"][0] < B["hip"][0] else -1.0))
                if kw.get("dmg"):
                    self.damage.append((vt, on, kw["dmg"]))
            elif k == "decap":
                self.decaps.append((t, kw["who"], f.joints(kw["who"], t),
                                    f.joints(kw["by"], t)))
                self.fx.append((vt, "decap", dict(kw, seed=seed, big=True)))
                # head bounce sounds, in sync with the head physics below
                J, A = f.joints(kw["who"], t), f.joints(kw["by"], t)
                R = R_HEAD * J["size"]
                y, vy = J["head"][1], 420.0
                tt, n = 0.0, 0
                while tt < 3 and n < 3:
                    vy -= 1500 / 240
                    y += vy / 240
                    if y <= R and vy < 0:
                        y = R
                        if abs(vy) * 0.35 >= 60:
                            self.cues.append((video_time(self.frames, t + tt), "thud",
                                              dict(v=0.5 / (n + 1))))
                        vy = -vy * 0.35
                        n += 1
                    tt += 1 / 240
            elif k == "dmg":
                A, B = f.joints(kw["by"], t), f.joints(kw["who"], t)
                pt = ((B["hip"][0] * 0.4 + B["neck"][0] * 0.6),
                      (B["hip"][1] * 0.4 + B["neck"][1] * 0.6))
                if kw.get("limb"):
                    a_, b_, u_ = kw["limb"]
                    pt = (B[a_][0] + (B[b_][0] - B[a_][0]) * u_, B[a_][1] + (B[b_][1] - B[a_][1]) * u_)
                dirx = 1.0 if B["hip"][0] > A["hip"][0] else -1.0
                self.add_wound(vt, kw["who"], B, pt, seed, kw.get("limb"))
                self.add_wound(vt, kw["who"], B, pt, seed + 1, kw.get("limb"))
                self.blood.append((vt, pt, dirx, 34 if kw.get("big") else 22, seed))
                self.damage.append((vt, kw["who"], kw["amt"]))
            elif k == "slam":
                A = f.joints(kw["by"], t)
                self.fx.append((vt, k, dict(kw, pt=(A["tip"][0], 2.0), seed=seed)))
                self.craters.append((vt, A["tip"][0], 1.0, seed))
            elif k in ("ground", "dust", "skid", "gust", "stomp"):
                self.fx.append((vt, k, dict(kw, pt=(kw["x"], 2.0), seed=seed)))
            elif k == "scrape":
                self.fx.append((vt, k, dict(kw, t0=t, seed=seed)))
                kw = dict(kw, vdur=video_time(self.frames, t + kw["dur"]) - vt)
            elif k == "radial":
                self.fx.append((vt, k, dict(kw, seed=seed)))
            elif k == "iai":
                self.iai_vt, self.iai_t = vt, t
                self.fx.append((vt, "iai", kw))
            elif k == "slowmo":
                self.slow_vt = (video_time(self.frames, kw["a0"]),
                                video_time(self.frames, kw["a1"]))
                self.slows.append(self.slow_vt)
                self.cues.append((self.slow_vt[0], "riser",
                                  dict(dur=self.slow_vt[1] - self.slow_vt[0] + 0.1)))
            elif k == "break":
                self.breaks.append((t, kw["who"], f.joints(kw["who"], t)))
            elif k == "freezeframe":
                # the story clock stops (build_timemap); the frame holds, drains of
                # colour except the blood, and the camera pushes in
                self.freezes.append((vt, vt + kw["dur"], kw))
            elif k == "cam":
                self.camev.append((vt, video_time(self.frames, kw["until"]), kw))
            elif k == "winner":
                self.win = (vt, kw["name"], kw.get("color", "#d8323c"), kw.get("fade", 0))
            elif k == "banner":
                self.banners.append((vt, kw["text"]))
            elif k == "frame":
                self.framing.append((vt, list(kw["ids"])))
                self.framing.sort(key=lambda e: e[0])
            elif k == "focus":
                end = kw.get("until")
                self.focus.append((vt, video_time(self.frames, end) if end else 1e9,
                                   kw["who"]))
            elif k in ("twinkle", "charge"):
                self.fx.append((vt, k, dict(kw, seed=seed)))
                if k == "charge":
                    self.cues.append((vt, "riser", dict(dur=kw["dur"])))
            if "drop_at" in kw:
                kw = dict(kw, vdrop=video_time(self.frames, kw["drop_at"]))
            if "duck_at" in kw:
                kw = dict(kw, vduck=video_time(self.frames, kw["duck_at"]))
            if "stop_at" in kw:
                kw = dict(kw, vstop=video_time(self.frames, kw["stop_at"]))
            self.cues.append((vt, k, kw))
        self.stop_ranges = []
        for t, k, kw in f.ev:
            if k != "hitstop":
                continue
            whos, m = set(), 3.0
            for t2, k2, kw2 in f.ev:
                if abs(t2 - t) < 0.02:
                    if k2 in ("hit", "dmg", "armor", "shieldhit", "shieldbreak"):
                        whos.add(kw2.get("on") or kw2.get("who") or f.other(kw2["by"]))
                        m = max(m, 7.0 if kw2.get("big") else 5.0)
                    elif k2 == "clash":
                        whos.update(f.pair(k2, kw2))
                        m = max(m, 5.0 if kw2.get("big") else 3.0)
            a = video_time(self.frames, t)
            self.stop_ranges.append((a, a + kw["dur"], whos, m))
        powers.finish(self)
        if f.scene:
            import norse
            norse.prepare(self)
            norse.prepare_village(self)
        self.auto_swooshes()

    def add_wound(self, vt, who, B, pt, seed, limb=None):
        if limb:
            rng = np.random.default_rng(seed + 5)
            self.wounds.setdefault(who, []).append(
                (vt, limb, rng.uniform(-0.6, 0.6), rng.uniform(9, 13)))
            return
        hx, hy = B["hip"]
        nx, ny = B["neck"]
        vx, vy = nx - hx, ny - hy
        L2 = vx * vx + vy * vy
        u = ((pt[0] - hx) * vx + (pt[1] - hy) * vy) / max(1e-6, L2)
        u = min(0.9, max(0.15, u))
        rng = np.random.default_rng(seed + 5)
        self.wounds.setdefault(who, []).append(
            (vt, u, rng.uniform(-0.9, 0.9), rng.uniform(10, 16)))

    def hp_at(self, who, vt, lag=0.0):
        hp = 100.0
        for et, w, amt in self.damage:
            if w == who and et + lag <= vt:
                hp -= amt
        return max(0.0, hp)

    def auto_swooshes(self):
        f = self.f
        skip = [self.iai_t] if self.iai_vt is not None else []
        twirls = [(t0 - 0.1, t0 + kw.get("dur", 0.15) + 0.1) for t0, k, kw in f.ev if k in ("twirl", "thrust")]
        for who in f.ids:
            st = f.tracks[who][1]
            if st.get("unarmed"):
                continue
            heavy = st.get("sword") in ("cleaver", "axe")
            scythe = st.get("sword") == "scythe"
            spear = st.get("sword") in ("spear", "scythe")
            last = -9
            dt = 1 / 240
            t = 0.0
            prev = None
            twin = st.get("twin")
            prev2, last2 = None, -9
            while t < f.end:
                J = f.joints(who, t)
                tip = J.get("blade_end", J["tip"])
                if twin and "tipb" in J:
                    if prev2 is not None and J["p"].get("nosw2", 0) < 0.5:
                        sp2 = math.hypot(J["tipb"][0] - prev2[0], J["tipb"][1] - prev2[1]) / dt
                        if sp2 > 1600 and t - last2 > 0.09 and t - last > 0.05:
                            self.cues.append((video_time(self.frames, t), "swoosh",
                                              dict(v=min(1.0, 0.5 + sp2 / 6000))))
                            last2 = t
                    prev2 = J["tipb"]
                if prev is not None and J["p"]["sheath"] < 0.5:
                    sp = math.hypot(tip[0] - prev[0], tip[1] - prev[1]) / dt
                    gap = 0.3 if heavy else 0.09
                    if sp > 1600 and t - last > gap and \
                            all(abs(t - s) > 0.2 for s in skip) and \
                            not (spear and any(a <= t <= b for a, b in twirls)):
                        self.cues.append((video_time(self.frames, t), "swoosh",
                                          dict(v=min(1.0, 0.5 + sp / 6000),
                                               heavy=heavy, spear=spear and not scythe,
                                               scythe=scythe)))
                        last = t
                prev = tip
                t += dt

        if f.chain is not None:
            t, last, dt = 0.0, -9, 1 / 120
            while t < f.end:
                sp = f.chain.speed(t)
                if sp > 1500 and t - last > 0.16:
                    self.cues.append((video_time(self.frames, t), "chainwhoosh",
                                      dict(v=min(1.0, 0.4 + sp / 5000))))
                    last = t
                t += dt

    # ---------------------------------------------------- camera
    def prepare_camera(self):
        f = self.f
        cams = []
        self.lifts = []      # camera crane (world units): >0 looks up, the ground slides down
        self.rolls = []      # dutch angle (degrees) from cam events
        cx = z = None
        ly = 0.0
        pad = getattr(f, "cam_pad", None) or 190
        cut_done = set()
        for i, t in enumerate(self.frames):
            vt = i / FPS
            ids_ = f.ids
            for fv, fids in self.framing:
                if fv <= vt:
                    ids_ = fids
            Js = [f.joints(w, t) for w in ids_ if isinstance(w, str)]
            xs = [J["hip"][0] for J in Js] + [w for w in ids_ if not isinstance(w, str)]
            for t0, who, J0, A0 in self.decaps:
                if t >= t0:   # keep the flying head in the shot
                    d_ = 1 if J0["hip"][0] > A0["hip"][0] else -1
                    xs.append(J0["hip"][0] + d_ * 170)
            foc = [w for a, b, w in self.focus if a <= vt < b]
            if foc:
                J = f.joints(foc[0], t)
                mid, dist = J["hip"][0], 160
            else:
                mid, dist = (min(xs) + max(xs)) / 2, max(xs) - min(xs)
            zk, slow_k = 1.0, 0.05
            tly, roll, snap = 0.0, 0.0, False
            for n_, (a, b, kw) in enumerate(self.camev):   # dramatic framing windows
                if a <= vt < b:
                    e0 = kw.get("ease", 0.4)
                    e1 = kw.get("ease_out", e0)
                    u = min(1, (vt - a) / e0, (b - vt) / e1)
                    u = u * u * (3 - 2 * u)
                    zk *= 1 + (kw.get("zoom", 1.3) - 1) * u
                    if kw.get("who"):
                        Jw = f.joints(kw["who"], t)
                        wx = Jw["hip"][0] + kw.get("dx", 0) * Jw["facing"]
                        mid += (wx - mid) * u * kw.get("pull", 0.6)
                        if kw.get("track_y"):    # crane up with a jumper
                            tly += max(0.0, Jw["hip"][1] - 110) * kw["track_y"] * u
                    elif kw.get("x") is not None:
                        mid += (kw["x"] - mid) * u * kw.get("pull", 0.6)
                    tly += kw.get("lift", 0) * u
                    roll += kw.get("roll", 0) * u
                    slow_k = kw.get("rate", 0.05)
                    if kw.get("cut") and n_ not in cut_done:   # hard cut: no glide in
                        cut_done.add(n_)
                        snap = True
            for a, b, kw in self.freezes:        # freeze-frame: slow push in
                if a <= vt < b:
                    u = (vt - a) / (b - a)
                    zk *= 1 + kw.get("zoom", 0.22) * (1 - (1 - u) ** 2)
                    if kw.get("x") is not None:
                        mid += (kw["x"] - mid) * min(1, u * 3)
                    slow_k = 0.08
            if self.wide:
                tz = min(self.W / (dist + 700), 2.8 * self.s)
            elif f.springy:
                tz = min(self.W / (dist + pad), 2.9 * self.s)
            else:
                tz = min(self.W / (dist + 260), 3.2 * self.s)
            for s0, s1 in self.slows:
                if s0 <= vt <= s1 + 0.05:
                    u = (vt - s0) / max(1e-3, s1 - s0)
                    tz *= 1 + 0.25 * min(1, u)
            tz *= zk
            if cx is None:
                cx, z = mid, tz
            cx += (mid - cx) * 0.10
            z += (tz - z) * (0.10 if tz < z else slow_k)
            ly += (tly - ly) * 0.12
            if snap:
                cx, z, ly = mid, tz, tly
            if self.iai_vt is not None and 0 <= vt - self.iai_vt < 0.2:
                cx, z = mid, tz
            cams.append((cx, z))
            self.lifts.append(ly)
            self.rolls.append(roll)
        self.cams = cams

    def tilt(self, vt):
        if not self.f.springy or self.frozen(vt):
            return 0.0
        a = 0.0
        rl = getattr(self, "rolls", None)
        if rl:
            a += rl[min(len(rl) - 1, max(0, int(round(vt * FPS))))]
        for et, k, d in self.fx:
            dt = vt - et
            if 0 <= dt < 1.2 and (d.get("big") or k == "slam"):
                a += 2.2 * d.get("v", 1.0) * math.exp(-dt * 4.5) * math.cos(dt * 18 + d.get("seed", 0))
        return max(-9.0, min(9.0, a))

    def radial(self, c, pt, flat, i):
        """Anime impact frame: speed lines bursting out of the hit point."""
        rng = np.random.default_rng(i * 7 + 3)
        px, py = pt
        for k in range(46):
            ang = rng.uniform(0, 2 * math.pi)
            r0 = rng.uniform(70, 160)
            r1 = r0 + rng.uniform(300, 1100)
            w = rng.uniform(2, 9)
            p_ = skia.Path()
            ca, sa = math.cos(ang), math.sin(ang)
            p_.moveTo(px + ca * r0, py + sa * r0)
            p_.lineTo(px + ca * r1 - sa * w, py + sa * r1 + ca * w)
            p_.lineTo(px + ca * r1 + sa * w, py + sa * r1 - ca * w)
            p_.close()
            c.drawPath(p_, fill(col(flat or "#ffffff", 0.9)))

    def frozen(self, vt):
        for a, b, kw in getattr(self, "freezes", []):
            if a <= vt < b:
                return a, b, kw
        return None

    def shake_punch(self, vt):
        sx = sy = punch = 0.0
        if self.frozen(vt):
            return sx, sy, punch
        if powers.stopped_vt(self, vt):
            return sx, sy, punch
        for et, k, d in self.fx:
            dt = powers.wdt(self, vt, et)
            if dt < 0 or dt > 1.0:
                continue
            m = {"clash": 8, "hit": 4, "slam": 34, "stomp": 7, "iai": 16, "boom": 22}.get(k, 0)
            m *= d.get("v", 1.0) * (2.0 if d.get("big") else 1.0)
            if m == 0:
                continue
            e = math.exp(-dt * (6 if k == "slam" else 9))
            sx += m * e * math.sin(dt * 87 + d.get("seed", 0))
            sy += m * e * math.cos(dt * 71 + 1.3 * d.get("seed", 0))
            if k in ("slam", "iai") or d.get("big"):
                punch += 0.12 * math.exp(-dt * 6)
            elif self.f.springy and k in ("hit", "clash"):
                punch += 0.05 * math.exp(-dt * 9)
        return sx * self.s, sy * self.s, punch

    # ---------------------------------------------------- background
    def background_night(self, c, cx, z, dark):
        """Moonlit courtyard: deep blue sky, stars, big pale moon, dark hills."""
        W, H, gy, s = self.W, self.H, self.gy, self.s
        sky = skia.Paint()
        sky.setShader(skia.GradientShader.MakeLinear(
            [(0, 0), (0, gy)], [col("#09090b").toColor(), col("#25242a").toColor()]))
        c.drawRect(skia.Rect(0, 0, W, gy), sky)
        rng = np.random.default_rng(4)
        for i in range(90):
            x = (rng.uniform(0, W * 1.3) - cx * 0.03 * s) % W
            y = rng.uniform(0, gy * 0.9)
            c.drawCircle(x, y, rng.uniform(0.8, 2.4) * s, fill(col("#ffffff", rng.uniform(0.3, 0.9))))
        mx = W * 0.62 - cx * 0.06 * s
        my = gy - (0.34 if self.wide else 0.25) * H
        R = 0.24 * min(W, H)
        c.drawCircle(mx, my, R * 1.5, fill(col("#d9d6cc", 0.07)))
        c.drawCircle(mx, my, R * 1.2, fill(col("#e6e2d6", 0.09)))
        c.drawCircle(mx, my, R, fill(col("#f4efd8")))
        c.drawCircle(mx - R * 0.3, my - R * 0.2, R * 0.16, fill(col("#e2dcc0", 0.7)))
        c.drawCircle(mx + R * 0.25, my + R * 0.3, R * 0.22, fill(col("#e2dcc0", 0.6)))
        for layer, (par, amp, color) in enumerate(((0.12, 2.3, "#1b1a1f"), (0.25, 1.4, "#121115"))):
            path = skia.Path()
            path.moveTo(0, gy)
            for i in range(0, W + 20, 20):
                wx = (i - W / 2) / (par * z) + cx * par + layer * 900
                h = 46 + 28 * math.sin(wx * 0.004) + 16 * math.sin(wx * 0.011 + 1) \
                    + 8 * math.sin(wx * 0.031)
                path.lineTo(i, gy - h * s * amp)
            path.lineTo(W, gy)
            path.close()
            c.drawPath(path, fill(col(color)))
        fl = skia.Paint()
        fl.setShader(skia.GradientShader.MakeLinear(
            [(0, gy), (0, H)], [col("#2b2a30").toColor(), col("#131216").toColor()]))
        c.drawRect(skia.Rect(0, gy, W, H), fl)
        lp = stroke(col("#66646e", 0.45), 2 * s)
        step = 140
        k0 = int((cx - W / z) // step) - 2
        for k in range(k0, k0 + int(2 * W / z / step) + 6):
            sx = W / 2 + (k * step - cx) * z
            c.drawLine(sx, gy, W / 2 + (sx - W / 2) * 3.2, H, lp)
        for j in range(1, 6):
            yy = gy + (H - gy) * (j / 6) ** 1.6
            c.drawLine(0, yy, W, yy, stroke(col("#66646e", 0.3), 1.5 * s))
        c.drawLine(0, gy, W, gy, stroke(col("#dcdae0"), 3.5 * s))
        if dark > 0:
            c.drawRect(skia.Rect(0, 0, W, H), fill(col("#050410", dark)))

    def background_meadow(self, c, cx, z, dark):
        """Day meadow: pale sky, far snowy mountains, green hills, grass floor."""
        W, H, gy, s = self.W, self.H, self.gy, self.s
        sky = skia.Paint()
        sky.setShader(skia.GradientShader.MakeLinear(
            [(0, 0), (0, gy)], [col("#9cc6e4").toColor(), col("#e8f1f4").toColor()]))
        c.drawRect(skia.Rect(0, 0, W, gy), sky)
        sxp = W * 0.72 - cx * 0.03 * s
        sy_ = gy - 0.36 * H
        c.drawCircle(sxp, sy_, 0.16 * W, fill(col("#fff8e0", 0.25)))
        c.drawCircle(sxp, sy_, 0.07 * W, fill(col("#fffaf0", 0.9)))
        rng = np.random.default_rng(11)
        for i in range(4):   # soft clouds
            x0 = (rng.uniform(0, W * 1.4) - cx * 0.02 * s) % (W * 1.4) - W * 0.2
            y0 = rng.uniform(0.12, 0.3) * gy
            for j in range(5):
                c.drawCircle(x0 + j * 34 * s, y0 + math.sin(j * 1.7) * 9 * s, (26 + 10 * math.sin(j * 2.3)) * s,
                             fill(col("#ffffff", 0.55)))
        # far mountains with snow caps
        def ridge(par, base, amp, seed):
            pts = []
            for i in range(0, W + 24, 12):
                wx = (i - W / 2) / (par * max(z, 1e-3)) * 0.35 + cx * par + seed
                h = base + amp * (0.55 * abs(math.sin(wx * 0.0021)) + 0.3 * abs(math.sin(wx * 0.0047 + 1.3))
                                  + 0.15 * math.sin(wx * 0.013 + 0.4))
                pts.append((i, gy - h * s))
            return pts
        far = ridge(0.04, 170, 380, 300)
        path = skia.Path()
        path.moveTo(0, gy)
        for q in far:
            path.lineTo(*q)
        path.lineTo(W, gy)
        path.close()
        c.drawPath(path, fill(col("#a9bccd")))
        snow = skia.Path()
        snow.moveTo(0, gy)
        top = min(q[1] for q in far)
        for q in far:
            snow.lineTo(q[0], q[1])
        for q in reversed(far):
            snow.lineTo(q[0], q[1] + max(0.0, (q[1] - top) * -0.0 + 70 * s - (q[1] - top) * 0.45))
        snow.close()
        c.save()
        c.clipRect(skia.Rect(0, 0, W, top + (gy - top) * 0.42))
        c.drawPath(snow, fill(col("#f6f9fc")))
        c.restore()
        c.drawPath(path, stroke(col("#8ea3b8", 0.6), 2 * s))
        # rolling green hills
        for par, base, amp, color, seed in ((0.12, 60, 60, "#8fbf6a", 900), (0.22, 26, 34, "#6fa653", 2000)):
            pth = skia.Path()
            pth.moveTo(0, gy)
            for i in range(0, W + 20, 20):
                wx = (i - W / 2) / (par * z) + cx * par + seed
                h = base + amp * (0.6 * math.sin(wx * 0.003) + 0.4 * math.sin(wx * 0.008 + 1))
                pth.lineTo(i, gy - h * s)
            pth.lineTo(W, gy)
            pth.close()
            c.drawPath(pth, fill(col(color)))
        fl = skia.Paint()
        fl.setShader(skia.GradientShader.MakeLinear(
            [(0, gy), (0, H)], [col("#7fb85c").toColor(), col("#4f8a3a").toColor()]))
        c.drawRect(skia.Rect(0, gy, W, H), fl)
        lp = stroke(col("#3f7230", 0.35), 2 * s)
        step = 140
        k0 = int((cx - W / z) // step) - 2
        for k in range(k0, k0 + int(2 * W / z / step) + 6):
            sx = W / 2 + (k * step - cx) * z
            c.drawLine(sx, gy, W / 2 + (sx - W / 2) * 3.2, H, lp)
        for j in range(1, 6):
            yy = gy + (H - gy) * (j / 6) ** 1.6
            c.drawLine(0, yy, W, yy, stroke(col("#3f7230", 0.22), 1.5 * s))
        # grass tufts along the fighting line (world-locked)
        gp = stroke(col("#3d6e2c"), 2.2 * s)
        k0 = int((cx - W / z) // 37) - 2
        for k in range(k0, k0 + int(2 * W / z / 37) + 4):
            wx = k * 37 + 13 * math.sin(k * 3.1)
            sx = W / 2 + (wx - cx) * z
            hgt = (7 + 5 * abs(math.sin(k * 1.9))) * z
            for dd in (-1, 0, 1):
                c.drawLine(sx, gy, sx + dd * 3.5 * z, gy - hgt * (1 - 0.25 * abs(dd)), gp)
        c.drawLine(0, gy, W, gy, stroke(col("#2c4a22"), 3.5 * s))
        if dark > 0:
            c.drawRect(skia.Rect(0, 0, W, H), fill(col("#0e1410", dark)))

    def background(self, c, cx, z, dark):
        if self.f.theme == "night":
            return self.background_night(c, cx, z, dark)
        if self.f.theme == "meadow":
            return self.background_meadow(c, cx, z, dark)
        if self.f.theme == "arena":
            import ancient
            return ancient.background_arena(self, c, cx, z, dark)
        if self.f.theme == "fjord":
            import norse
            return norse.background_fjord(self, c, cx, z, dark)
        W, H, gy = self.W, self.H, self.gy
        sky = skia.Paint()
        sky.setShader(skia.GradientShader.MakeLinear(
            [(0, 0), (0, gy)], [col("#eadfcb").toColor(), col("#f7f2e9").toColor()]))
        c.drawRect(skia.Rect(0, 0, W, gy), sky)
        sxp = W / 2 - cx * 0.08 * self.s
        c.drawCircle(sxp, gy - (0.30 if self.wide else 0.22) * H, 0.30 * min(W, H),
                     fill(col("#e6a48f", 0.42)))
        path = skia.Path()
        path.moveTo(0, gy)
        for i in range(0, W + 20, 20):
            wx = (i - W / 2) / (0.25 * z) + cx * 0.25
            h = 40 + 25 * math.sin(wx * 0.004) + 15 * math.sin(wx * 0.011 + 1) \
                + 8 * math.sin(wx * 0.031)
            path.lineTo(i, gy - h * self.s * 1.4)
        path.lineTo(W, gy)
        path.close()
        c.drawPath(path, fill(col("#d9c9b0", 0.8)))
        fl = skia.Paint()
        fl.setShader(skia.GradientShader.MakeLinear(
            [(0, gy), (0, H)], [col("#e2d5bf").toColor(), col("#cdbb9f").toColor()]))
        c.drawRect(skia.Rect(0, gy, W, H), fl)
        lp = stroke(col("#b9a585", 0.55), 2 * self.s)
        step = 140
        k0 = int((cx - W / z) // step) - 2
        for k in range(k0, k0 + int(2 * W / z / step) + 6):
            sx = W / 2 + (k * step - cx) * z
            c.drawLine(sx, gy, W / 2 + (sx - W / 2) * 3.2, H, lp)
        for j in range(1, 6):
            yy = gy + (H - gy) * (j / 6) ** 1.6
            c.drawLine(0, yy, W, yy, stroke(col("#b9a585", 0.35), 1.5 * self.s))
        c.drawLine(0, gy, W, gy, stroke(col("#2a2622"), 3.5 * self.s))
        if dark > 0:
            c.drawRect(skia.Rect(0, 0, W, H), fill(col("#120e14", dark)))

    # ---------------------------------------------------- pieces
    def tails(self, who, t):
        f = self.f
        S = f.tracks[who][1].get("size", 1.0)
        L = 10 if f.tracks[who][1].get("fast") else 7
        pts_a, pts_b = [], []
        for k in range(L):
            J = f.joints(who, t - k * 0.03)
            hx, hy = J["head"]
            fc = J["facing"]
            flut = math.sin(t * 15 + k * 0.9) * k * 1.4
            base = (hx - fc * (R_HEAD - 2) * S, hy + 3)
            if f.tracks[who][1].get("locks"):
                base = (hx - fc * (R_HEAD - 3) * S, hy - 6 * S)
                pts_a.append((base[0] - fc * k * 2.6, base[1] - k * 3.6 + flut * 0.25))
                pts_b.append((base[0] - fc * k * 3.4, base[1] - k * 2.6 - flut * 0.2))
                continue
            pts_a.append((base[0] - fc * k * 7, base[1] - k * 1.2 + flut))
            pts_b.append((base[0] - fc * k * 6, base[1] - k * 3.2 - flut * 0.8))
        J = f.joints(who, t)
        hx, hy = J["head"]
        if f.tracks[who][1].get("locks"):
            pts_a[0] = pts_b[0] = (hx - J["facing"] * (R_HEAD - 3) * S, hy - 6 * S)
            return pts_a, pts_b
        pts_a[0] = pts_b[0] = (hx - J["facing"] * (R_HEAD - 2) * S, hy + 3)
        if f.springy:
            pts_a, pts_b = clamp_chain(pts_a, 8 * S), clamp_chain(pts_b, 7 * S)
        return pts_a, pts_b

    def tassel(self, c, who, t, flat):
        """Red horsehair tassel under the spearhead: trails behind every move."""
        f = self.f
        st = f.tracks[who][1]
        if st.get("sword") != "spear" or not st.get("tassel"):
            return
        J = f.joints(who, t)
        if J["p"].get("broken", 0) > 0.5:
            return
        S = J["size"]
        off = 12 + st.get("blade", 72) - st.get("head_len", 26) - 3

        def anchor(tt):
            K = f.joints(who, tt)
            hx, hy = K["haf"]
            sx, sy = K["sw_dir"]
            return hx + sx * off * S * K["size"], hy + sy * off * S * K["size"]
        for strand in range(3):
            pts = []
            for k in range(8):
                ax, ay = anchor(t - k * 0.018)
                fl = math.sin(t * 19 + k * 0.8 + strand * 2.1) * k * 0.9
                pts.append((ax + fl * 0.4, ay - k * k * 0.32 - k * 1.2 + fl * 0.3 - strand * 1.5))
            pts[0] = anchor(t)
            pts = clamp_chain(pts, (4.2 + strand * 0.6) * S)
            polyline(c, pts, stroke(col(flat or st["tassel"]), (4.6 - strand) * S))

    def jitter(self, who, i):
        """Shake a fighter in place while the hit-stop holds the frame."""
        vt = i / FPS
        for a, b, whos, m in self.stop_ranges:
            if who in whos and a <= vt < b:
                u = (vt - a) / max(1e-3, b - a)
                return m * (1 - u) * (1 if i % 2 else -1), 0.0
        return 0.0, 0.0

    def blade_trail(self, c, who, t, color, second=False):
        f = self.f
        st = f.tracks[who][1]
        if st.get("twin") and not second:
            self.blade_trail(c, who, t, color, True)
        N, dt = 10, 0.012
        prev = None
        for k in range(N):
            J = f.joints(who, t - k * dt)
            if st.get("twin"):
                if J["p"].get("nosw2" if second else "nosw", 0) > 0.5:
                    break
                import chain
                J = chain.sword_view(J, second)
            if J["p"]["sheath"] > 0.5 or (k and J["facing"] != fc0):
                break
            if st.get("sword") == "sickle" and J["p"].get("nosw", 0) > 0.5:
                break
            if not k:
                fc0 = J["facing"]
            if "blade_end" in J:
                tip, base = J["blade_end"], J["tip"]
            else:
                g, tip = J["guard"], J["tip"]
                q = st.get("trail_from", 0.3)
                base = (g[0] + (tip[0] - g[0]) * q, g[1] + (tip[1] - g[1]) * q)
            if prev is not None:
                pt, pb = prev
                if math.hypot(tip[0] - pt[0], tip[1] - pt[1]) > 3.0:
                    path = skia.Path()
                    path.moveTo(*pt)
                    path.lineTo(*tip)
                    path.lineTo(*base)
                    path.lineTo(*pb)
                    path.close()
                    c.drawPath(path, fill(col(color, st.get("trail_a", 0.75) * (1 - k / N) ** 1.3)))
            prev = (tip, base)

    def ghosts(self, c, who, t, style, flat):
        f = self.f
        a, b = f.joints(who, t), f.joints(who, t - 1 / 60)
        sp = math.hypot(a["hip"][0] - b["hip"][0], a["hip"][1] - b["hip"][1]) * 60
        if sp < (1600 if f.drawn else 600):
            return
        n = 7 if style.get("fast") else 4
        a0 = 0.38
        if f.drawn:   # afterimages only on the very fastest moves, and faint
            n, a0 = (3 if style.get("fast") else 2), 0.2
        for k in range(1, n + 1):
            J = f.joints(who, t - k * (0.016 if f.drawn else 0.011))
            draw_fighter(c, J, style, alpha=a0 * (1 - k / (n + 1)), flat=flat)

    SMEAR_SEGS = (("sho", "elf", "haf"), ("sho", "elb", "hab"), ("hip", "knf", "ftf"),
                  ("hip", "knb", "ftb"))

    def smear(self, c, who, i, t, style, flat):
        """Smear frames (fluid fights): when a limb or the weapon swings far
        between two frames (measured relative to the hips, so plain travel
        doesn't count; ghosts handle that), fill the arc it swept with solid
        in-betweens pinned to the current body, like a hand-drawn smear."""
        if not self.f.fluid or i == 0:
            return
        f = self.f
        tp = self.frames[i - 1]
        if t - tp <= 1e-5:
            return
        J1, J0 = f.joints(who, t), f.joints(who, tp)
        if J1["p"].get("hidden") or J1["facing"] != J0["facing"]:
            return
        S = J1["size"]
        W = style.get("limb", 8.5) * S
        thr = 14.0 * S
        h1, h0 = J1["hip"], J0["hip"]

        def rel(J, k):
            return (J[k][0] - J["hip"][0], J[k][1] - J["hip"][1])

        def dist(k):
            a, b = rel(J1, k), rel(J0, k)
            return math.hypot(a[0] - b[0], a[1] - b[1])
        segs = [seg for seg in self.SMEAR_SEGS if max(dist(k) for k in seg[1:]) > thr]
        armed = J1["p"]["sheath"] < 0.5 and not style.get("unarmed")
        wkeys = ("w0", "tip") + (("blade_end",) if "blade_end" in J1 else ())
        wd = max(dist(k) for k in wkeys) if armed else 0
        if not segs and wd <= thr * 2:
            return
        n = int(min(10, max(2, max([wd] + [dist(sg[-1]) for sg in segs]) / (W * 0.8))))
        Js = [f.joints(who, tp + (t - tp) * k / n) for k in range(n + 1)]

        def P(K, k):   # point k of in-between K, pinned to the current hips
            return (K[k][0] - K["hip"][0] + h1[0], K[k][1] - K["hip"][1] + h1[1])
        body = flat or style["body"]
        c.saveLayer(None, fill(col("#ffffff", 0.8)))
        if armed and wd > thr * 2:
            wc = flat or style.get("trail", "#ffffff")
            sf = style.get("smear_from")    # long polearms: smear only the head end

            def WP(K):
                if sf is None:
                    return [P(K, k) for k in wkeys]
                a_, b_ = P(K, "w0"), P(K, "tip")
                return [(a_[0] + (b_[0] - a_[0]) * sf, a_[1] + (b_[1] - a_[1]) * sf), b_]
            wa = style.get("smear_a", 0.8)
            for a, b in zip(Js[:-1], Js[1:]):
                pa, pb_ = WP(a), WP(b)
                for k in range(len(pa) - 1):
                    path = skia.Path()
                    path.moveTo(*pa[k])
                    path.lineTo(*pa[k + 1])
                    path.lineTo(*pb_[k + 1])
                    path.lineTo(*pb_[k])
                    path.close()
                    c.drawPath(path, fill(col(wc, wa)))
        if f.drawn:
            # one solid swept shape per limb (a drawn smear), not repeated limbs
            c.restore()
            c.saveLayer(None, fill(col("#ffffff", 0.5)))
            for seg in segs:
                pc = flat or (style["back"] if seg[1] in ("elb", "knb") else body)
                pf = fill(col(pc))
                pe = stroke(col(pc), W * 0.7)
                for a, b in zip(Js[:-1], Js[1:]):
                    for k0, k1 in zip(seg[:-1], seg[1:]):
                        path = skia.Path()
                        path.moveTo(*P(a, k0))
                        path.lineTo(*P(a, k1))
                        path.lineTo(*P(b, k1))
                        path.lineTo(*P(b, k0))
                        path.close()
                        c.drawPath(path, pf)
                        c.drawPath(path, pe)
            c.restore()
            return
        for seg in segs:
            pc = flat or (style["back"] if seg[1] in ("elb", "knb") else body)
            pnt = stroke(col(pc), W * 0.9)
            for K in Js[:-1]:
                polyline(c, [P(K, k) for k in seg], pnt)
        c.restore()

    def speed_lines(self, c, who, t, color):
        """Horizontal streaks behind a fighter moving very fast."""
        f = self.f
        a, b = f.joints(who, t), f.joints(who, t - 1 / 60)
        vx = (a["hip"][0] - b["hip"][0]) * 60
        if abs(vx) < 1500:
            return
        rng = np.random.default_rng(int(t * 1000))
        hx, hy = a["hip"]
        for i in range(9):
            y = hy + rng.uniform(-70, 90)
            ln = rng.uniform(120, 320)
            x0 = hx - np.sign(vx) * rng.uniform(20, 80)
            c.drawLine(x0, y, x0 - np.sign(vx) * ln, y,
                       stroke(col(color, 0.55), rng.uniform(1.5, 3.5)))

    def star(self, c, x, y, r, a, n, seed, color="#ffcf5a"):
        rng = np.random.default_rng(seed + 99)
        path = skia.Path()
        rot = rng.uniform(0, 1)
        for i in range(2 * n):
            rr = r if i % 2 == 0 else r * 0.28
            ang = (i / (2 * n) + rot) * 2 * math.pi
            px, py = x + math.cos(ang) * rr, y + math.sin(ang) * rr
            path.moveTo(px, py) if i == 0 else path.lineTo(px, py)
        path.close()
        c.drawPath(path, fill(col("#ffffff", a)))
        c.drawPath(path, stroke(col(color, a), 2))

    def dust(self, c, rng, px, dt, v, life=1.0, spread=1.0, color="#b9a17e"):
        if self.f.theme == "fjord" and color == "#b9a17e":
            color = "#dfe7ef"      # kicked-up snow
        for i in range(int(8 * v) + 3):
            side = -1 if i % 2 else 1
            spd = rng.uniform(40, 170) * v * spread
            x = px + side * spd * (1 - math.exp(-dt * 4)) / 1.2
            y = 12 + rng.uniform(5, 40) * dt * v
            r = (6 + 30 * v * (1 - math.exp(-dt * 5))) * rng.uniform(0.7, 1.2)
            a = 0.5 * max(0, 1 - dt / life) ** 1.5
            c.drawCircle(x, y, r, fill(col(color, a)))

    def cracks(self, c, rng, px, dt, n, reach, life):
        a = 0.9 * max(0, 1 - dt / life)
        for i in range(n):
            side = -1 if i % 2 else 1
            x, pts = px, [(px, 1)]
            for j in range(4):
                x += side * rng.uniform(0.5, 1.2) * reach / 4
                pts.append((x, 1 - rng.uniform(1, 9) * (j + 1) * 0.6))
            polyline(c, pts, stroke(col("#3a3128", a), 2.6))

    def weapon_contact(self, t, d=None):
        f = self.f
        a_id, b_id = f.pair("clash", d or {})
        if f.drawn:
            import contact
            return contact.contact_point(f, t, a_id, b_id)[1]
        a, b = f.joints(a_id, t), f.joints(b_id, t)
        return seg_closest(a["w0"], a["tip"], b["w0"], b["tip"])

    def weapons_over_sparks(self, c, t, vt, flat):
        """Right after a clash, draw both weapons again on top of the spark
        burst, so the X of the crossing blades stays readable through it."""
        if not any(k == "clash" and 0 <= vt - et < 0.3 for et, k, d in self.fx):
            return
        from draw import draw_scythe, draw_sword
        for who in self.f.ids:
            tr, style = self.f.tracks[who]
            J = self.f.joints(who, t)
            p = J["p"]
            if p.get("hidden") or p.get("broken", 0) >= 0.5 or style.get("unarmed"):
                continue
            jx, jy = self.jitter(who, int(round(vt * FPS)))
            c.save()
            c.translate(jx, jy)
            if style.get("sword") == "scythe":
                draw_scythe(c, J, style, 1.0, flat)
            elif style.get("sword") == "sickle":
                import chain
                if p.get("nosw", 0) < 0.5:
                    chain.draw_sickle(c, J, style, 1.0, flat)
            elif style.get("twin"):
                import chain
                for second, key in ((False, "nosw"), (True, "nosw2")):
                    if p.get(key, 0) < 0.5:
                        draw_sword(c, chain.sword_view(J, second), flat or style["steel"],
                                   flat or "#222222", 1.0, 0, "katana")
            elif style.get("sword") == "axe" and style.get("axe_kind") == "bearded":
                import norse
                norse.draw_bearded_axe(c, J, style, 1.0, flat)
            elif style.get("sword") == "axe":
                from draw import draw_axe
                draw_axe(c, J, style, 1.0, flat)
            elif style.get("sword") == "ninjato":
                import norse
                if p["sheath"] < 0.5 and p.get("nosw", 0) < 0.5:
                    norse.draw_ninjato(c, J, style, 1.0, flat, p.get("broken", 0))
            elif style.get("sword") != "spear" and p["sheath"] < 0.5:
                draw_sword(c, J, flat or style["steel"], flat or "#222222", 1.0,
                           0, style.get("sword", "katana"))
            c.restore()

    def draw_fx(self, c, vt):
        t_now = self.frames[min(self.n - 1, int(round(vt * FPS)))]
        for et, k, d in self.fx:
            if k == "scrape" and d["t0"] <= t_now <= d["t0"] + d["dur"] + 0.4:
                f = self.f
                rng = np.random.default_rng(d["seed"])
                tt = d["t0"]
                while tt < min(t_now, d["t0"] + d["dur"]):
                    px, py = self.weapon_contact(tt, d)
                    for j in range(3):
                        age = t_now - tt
                        life = rng.uniform(0.15, 0.4)
                        ang = rng.uniform(0, 2 * math.pi)
                        sp = rng.uniform(200, 700)
                        vx, vy = math.cos(ang) * sp, math.sin(ang) * sp + 200
                        if age > life:
                            continue
                        x = px + vx * age
                        y = py + vy * age - 900 * age * age
                        c.drawLine(x, y, x - vx * 0.02, y - (vy - 1800 * age) * 0.02,
                                   stroke(col("#ffd36b", 1 - age / life), 2.4))
                    tt += 1 / 120
                if t_now <= d["t0"] + d["dur"]:
                    px, py = self.weapon_contact(t_now, d)
                    fl = 0.7 + 0.3 * math.sin(t_now * 90)
                    c.drawCircle(px, py, 22 * fl, fill(col("#ffd36b", 0.35)))
                    c.drawCircle(px, py, 9 * fl, fill(col("#ffffff", 0.9)))
                continue
            if k == "radial":
                continue
            dt = powers.wdt(self, vt, et)
            if dt < 0:
                continue
            rng = np.random.default_rng(d.get("seed", 0) + 11)
            px, py = d.get("pt", (0, 0))
            if k == "clash" and dt < 0.5:
                big = d.get("big", False)
                n = 30 if big else 14
                for i in range(n):
                    ang = rng.uniform(0, 2 * math.pi)
                    spd = rng.uniform(250, 900) * (1.4 if big else 1)
                    vx, vy = math.cos(ang) * spd, math.sin(ang) * spd + 150
                    life = rng.uniform(0.18, 0.45)
                    if dt > life:
                        continue
                    x = px + vx * dt
                    y = py + vy * dt - 700 * dt * dt
                    tx, ty = x - vx * 0.025, y - (vy - 1400 * dt) * 0.025
                    c.drawLine(x, y, tx, ty, stroke(col("#ffd36b", 1 - dt / life), 2.6))
                if dt < 0.14:
                    r = (34 if big else 18) + dt * (700 if big else 450)
                    self.star(c, px, py, r, 1 - dt / 0.14, 8 if big else 6, d["seed"])
                if big and dt < 0.3:
                    r = 20 + dt * 1100
                    c.drawCircle(px, py, r, stroke(col("#ffffff", 0.8 * (1 - dt / 0.3)),
                                                   6 * (1 - dt / 0.3) + 1))
            elif k == "hit" and dt < 0.22 and self.f.drawn and \
                    d.get("part") in ("ftf", "ftb", "haf", "hab", "hilt0", "chain"):
                # blunt blow: a punch ring and dust, no cut mark
                a = 1 - dt / 0.22
                c.drawCircle(px, py, 10 + dt * 260, stroke(col("#ffffff", 0.85 * a), 5 * a + 1))
                for i in range(7):
                    an = rng.uniform(0, 2 * math.pi)
                    c.drawLine(px + math.cos(an) * (14 + dt * 200), py + math.sin(an) * (14 + dt * 200),
                               px + math.cos(an) * (26 + dt * 330), py + math.sin(an) * (26 + dt * 330),
                               stroke(col("#ffffff", a), 3 * a + 0.5))
            elif k == "hit" and dt < 0.3:
                # bright slash mark across the body + small sparks
                ang = rng.uniform(-0.9, 0.9) + (math.pi / 2 if rng.random() < 0.4 else 0)
                L = 55 * min(1, dt / 0.04)
                a = 1 - dt / 0.3
                ux, uy = math.cos(ang), math.sin(ang)
                c.drawLine(px - ux * L, py - uy * L, px + ux * L, py + uy * L,
                           stroke(col("#ffffff", a), 7 * a + 1))
                c.drawLine(px - ux * L, py - uy * L, px + ux * L, py + uy * L,
                           stroke(col("#7fd4ff", a), 2.5))
                for i in range(8):
                    an = rng.uniform(0, 2 * math.pi)
                    sp = rng.uniform(200, 600)
                    x = px + math.cos(an) * sp * dt
                    y = py + math.sin(an) * sp * dt - 600 * dt * dt
                    c.drawCircle(x, y, 2.5, fill(col("#fff1b8", a)))
                if d.get("big") and dt < 0.12:
                    self.star(c, px, py, 26 + dt * 400, 1 - dt / 0.12, 7, 3)
            elif k == "slam":
                v = d.get("v", 1.0)
                if dt < 0.6:   # shockwave ring along the ground
                    for side in (-1, 1):
                        r = 30 + dt * 900
                        a = 0.8 * (1 - dt / 0.6)
                        c.drawOval(skia.Rect(px - r, -8 - r * 0.06, px + r, 8 + r * 0.06),
                                   stroke(col("#fff7e6", a), 7 * (1 - dt / 0.6) + 1))
                if dt < 0.12:
                    self.star(c, px, 10, 60 + dt * 900, 1 - dt / 0.12, 9, d["seed"])
                if dt < 1.6:
                    self.dust(c, rng, px, dt, 2.2 * v, life=1.6, spread=1.6)
                if dt < 1.3:   # rocks
                    for i in range(16):
                        vx = rng.uniform(-420, 420)
                        vy = rng.uniform(300, 750)
                        x = px + vx * dt
                        y = 4 + vy * dt - 1300 * dt * dt
                        if y < 0:
                            continue
                        r = rng.uniform(3, 7)
                        c.drawRect(skia.Rect(x - r, y - r, x + r, y + r),
                                   fill(col("#5b4a39", 1 - dt / 1.3)))
                if dt < 4.0:
                    self.cracks(c, rng, px, dt, 10, 230, 4.0)
            elif k in ("dust", "ground", "skid", "gust", "stomp") and dt < 1.0:
                v = d.get("v", 1.0)
                if k == "ground":
                    self.dust(c, rng, px, dt, 1.6 * v)
                    if dt < 1.6:
                        self.cracks(c, rng, px, dt, 7, 90, 1.6)
                elif k == "stomp":
                    self.dust(c, rng, px, dt, 0.7 * v, life=0.7)
                elif k == "skid":
                    self.dust(c, rng, px, dt, 0.9 * v, life=0.8, spread=0.6)
                elif k == "gust":
                    for i in range(6):
                        y = rng.uniform(20, 140)
                        x = px + rng.uniform(-60, 60) - 600 * dt * (1 if i % 2 else 0.8)
                        a = 0.6 * (1 - dt)
                        c.drawLine(x, y, x + 120, y, stroke(col("#ffffff", a), 3))
                else:
                    self.dust(c, rng, px, dt, v)
            elif k == "charge":
                dur = d["dur"]
                if dt < dur + 0.1:
                    who = "S"
                    J = self.f.joints(who, self.frames[min(self.n - 1, int(vt * FPS))])
                    hx, hy = J["hip"]
                    for i in range(14):
                        ph = (dt * 3 + i / 14) % 1
                        ang = i * 2.4
                        r0 = 120 * (1 - ph)
                        x, y = hx + math.cos(ang) * r0, hy + math.sin(ang) * r0 * 0.8
                        c.drawLine(x, y, x + math.cos(ang) * 22, y + math.sin(ang) * 18,
                                   stroke(col("#5fc2ff", 0.8 * ph), 3))
                    c.drawCircle(hx, hy, 90 + 10 * math.sin(dt * 40),
                                 fill(col("#5fc2ff", 0.12 + 0.1 * dt / dur)))

    BLOOD = "#b5121b"

    def draw_blood(self, c, vt, flat):
        g = 1500.0
        for et, (px, py), dirx, n, seed in self.blood:
            dt = powers.wdt(self, vt, et)
            if dt < 0:
                continue
            rng = np.random.default_rng(seed + 77)
            for i in range(n):
                vx = dirx * rng.uniform(80, 520) + rng.uniform(-60, 60)
                vy = rng.uniform(-50, 420)
                r = rng.uniform(2.2, 5.0)
                # time when the drop hits the ground (y = 0)
                tl = (vy + math.sqrt(vy * vy + 2 * g * max(py, 1))) / g
                if dt < tl:
                    x = px + vx * dt
                    y = py + vy * dt - 0.5 * g * dt * dt
                    sp = math.hypot(vx, vy - g * dt)
                    stretch = min(3.0, 1 + sp / 400)
                    ang = math.atan2(vy - g * dt, vx)
                    ux, uy = math.cos(ang), math.sin(ang)
                    c.drawLine(x - ux * r * stretch, y - uy * r * stretch, x, y,
                               stroke(col(flat or self.BLOOD), r * 1.6))
                elif not flat and i % 3 == 0:
                    lx = px + vx * tl
                    if self.f.terrain:
                        import terrain
                        e_ = terrain.edge_at(self, self.frames[min(self.n - 1, int(round(vt * FPS)))])
                        if e_ is not None and lx > e_ - 4:
                            continue      # fell into the valley
                    grow = min(1, (dt - tl) / 0.15)
                    w = r * (1.0 + 0.8 * grow)
                    c.drawOval(skia.Rect(lx - w, -6.5, lx + w, -2.5),
                               fill(col(self.BLOOD, 0.75)))
            if dt < 0.12:   # burst at the wound
                a = 1 - dt / 0.12
                for i in range(8):
                    an = dirx * 0 + rng.uniform(-1.2, 1.2) + (0 if dirx > 0 else math.pi)
                    L = 18 + dt * 400
                    c.drawLine(px, py, px + math.cos(an) * L, py + math.sin(an) * L,
                               stroke(col(flat or self.BLOOD, a), 4 * a + 1))

    def shield_pieces(self, c, t, flat):
        """The split shield: two halves fly apart, bounce and lie flat."""
        for bt, who, J, push in self.shield_breaks:
            if t < bt:
                continue
            st = self.f.tracks[who][1]
            S = J["size"]
            ctr, up, ac = shield_frame(J)
            a0 = math.atan2(up[1], up[0])
            for side in (-1, 1):
                x, y = ctr[0] + ac[0] * side * 6, ctr[1] + ac[1] * side * 6
                vx = push * 160 + side * ac[0] * 170
                vy = 330 + side * 60
                a, w = a0, side * 9.0
                dt, tt = 1 / 240, 0.0
                while tt < t - bt:
                    vy -= 1500 * dt
                    x += vx * dt
                    y += vy * dt
                    a += w * dt
                    if y <= 7 * S and vy < 0:
                        y = 7 * S
                        vy = -vy * 0.3
                        vx *= 0.55
                        w *= 0.4
                        if abs(vy) < 50:
                            vy = 0
                            w = 0
                            a += (round(a / math.pi) * math.pi - a) * 0.08
                    tt += dt
                up_ = (math.cos(a), math.sin(a))
                ac_ = (up_[1], -up_[0])
                draw_shield(c, (x, y), up_, ac_, S, st, 1.0, flat, half=side)

    def head_piece(self, c, t, flat):
        """The cut-off head: flies, bounces, then rolls to a stop."""
        f = self.f
        for t0, who, J, A in self.decaps:
            if t < t0:
                continue
            st = f.tracks[who][1]
            S = J["size"]
            R = R_HEAD * S * st.get("head", 1.0)
            dirx = 1.0 if J["hip"][0] > A["hip"][0] else -1.0
            x, y = J["head"]
            vx, vy, ang, w = dirx * 150, 420, 0.0, dirx * -12
            dt, tt = 1 / 240, 0.0
            trail = []
            while tt < t - t0:
                vy -= 1500 * dt
                x += vx * dt
                y += vy * dt
                if y <= R and vy < 0:
                    y = R
                    vy = -vy * 0.35
                    vx *= 0.7
                    if abs(vy) < 60:
                        vy = 0
                if y <= R + 0.5 and vy == 0:
                    vx *= 0.985
                    w = -vx / R
                ang += w * dt
                tt += dt
                trail.append((x, y))
            c.drawCircle(x, y, R, fill(col(flat or st["body"])))
            if st.get("helm"):
                draw_helm(c, x, y, math.cos(ang + math.pi / 2), math.sin(ang + math.pi / 2),
                          math.cos(ang) * J["facing"], math.sin(ang) * J["facing"], R, S, st, 1.0, flat)
            if st.get("band"):
                ux, uy = math.cos(ang + math.pi / 2), math.sin(ang + math.pi / 2)
                rx, ry = math.cos(ang), math.sin(ang)
                cx, cy = x + ux * 3 * S, y + uy * 3 * S
                c.drawLine(cx - rx * R, cy - ry * R, cx + rx * R, cy + ry * R,
                           stroke(col(flat or st["band"]), 4.5 * S, skia.Paint.kButt_Cap))
                # scarf tails trailing behind the head
                tl = [(x - rx * R, y - ry * R)]
                for k in range(1, 6):
                    i = max(0, len(trail) - 1 - k * 6)
                    px_, py_ = trail[i] if trail else (x, y)
                    tl.append((px_ - rx * R - k * 2 * dirx, py_ - ry * R + 1))
                polyline(c, tl, stroke(col(flat or st["band"]), 3.4 * S))
            # cut face of the neck
            c.drawCircle(x - math.cos(ang + math.pi / 2) * R * 0.9,
                         y - math.sin(ang + math.pi / 2) * R * 0.9, R * 0.35,
                         fill(col(flat or "#7a0a10")))

    def neck_fountain(self, c, t, flat):
        f = self.f
        g = 1500.0
        for t0, who, J0, A in self.decaps:
            if t < t0:
                continue
            rng = np.random.default_rng(91)
            te = t0
            i = 0
            while te < min(t, t0 + 2.2):
                J = f.joints(who, te)
                nx, ny = J["neck"]
                hx, hy = J["hip"]
                L = math.hypot(nx - hx, ny - hy)
                ux, uy = (nx - hx) / L, (ny - hy) / L
                k = (te - t0) / 2.2
                pulse = 0.65 + 0.35 * math.sin(te * 28)
                sp = (420 * (1 - 0.75 * k) * pulse) * rng.uniform(0.8, 1.15)
                spread = rng.uniform(-0.35, 0.35)
                vx = (ux * math.cos(spread) - uy * math.sin(spread)) * sp
                vy = (ux * math.sin(spread) + uy * math.cos(spread)) * sp
                age = t - te
                r = rng.uniform(2.0, 4.2)
                tl = (vy + math.sqrt(vy * vy + 2 * g * max(ny, 1))) / g
                if age < tl:
                    x = nx + vx * age
                    y = ny + vy * age - 0.5 * g * age * age
                    a = math.atan2(vy - g * age, vx)
                    c.drawLine(x - math.cos(a) * r * 2.2, y - math.sin(a) * r * 2.2, x, y,
                               stroke(col(flat or self.BLOOD), r * 1.6))
                elif not flat and i % 5 == 0:
                    lx = nx + vx * tl
                    c.drawOval(skia.Rect(lx - r * 1.6, -6.5, lx + r * 1.6, -2.5),
                               fill(col(self.BLOOD, 0.75)))
                te += 0.022
                i += 1

    def draw_wounds(self, c, who, J, vt, flat):
        S = J["size"]
        hx, hy = J["hip"]
        nx, ny = J["neck"]
        base = math.atan2(ny - hy, nx - hx)
        for et, u, ang, ln in self.wounds.get(who, []):
            if vt < et:
                continue
            if isinstance(u, tuple):    # a cut on a limb: (joint a, joint b, u)
                ja, jb, uu = u
                x, y = J[ja][0] + (J[jb][0] - J[ja][0]) * uu, J[ja][1] + (J[jb][1] - J[ja][1]) * uu
                a = math.atan2(J[jb][1] - J[ja][1], J[jb][0] - J[ja][0]) + math.pi / 2 + ang
            else:
                x, y = hx + (nx - hx) * u, hy + (ny - hy) * u
                a = base + math.pi / 2 + ang
            L = ln * S * 0.5 * min(1, (vt - et) / 0.05)
            ux, uy = math.cos(a), math.sin(a)
            c.drawLine(x - ux * L, y - uy * L, x + ux * L, y + uy * L,
                       stroke(col(flat or "#5a0508"), 4.2 * S))
            c.drawLine(x - ux * L * 0.8, y - uy * L * 0.8, x + ux * L * 0.8,
                       y + uy * L * 0.8, stroke(col(flat or "#ff4a4a"), 1.6 * S))
            # a drip running down
            dl = min(16, (vt - et) * 10) * S
            if dl > 1:
                c.drawLine(x, y, x + 1.0, y - dl, stroke(col(flat or self.BLOOD, 0.9), 2.2 * S))

    def draw_craters(self, c, vt, flat):
        snow = self.f.theme == "fjord"
        PIT, SLAB, LINE, CRACK = (("#7e8c99", "#e9eff4", "#8c9cad", "#6b7a88") if snow
                                  else ("#3b2f25", "#8a7258", "#3b2f25", "#3a3128"))
        for et, x0, size, seed in self.craters:
            if vt < et:
                continue
            rng = np.random.default_rng(seed + 31)
            u = min(1, (vt - et) / 0.08)
            w = 150 * size * u * (0.5 if snow else 1.0)
            # broken pit cut into the floor (below the ground line)
            path = skia.Path()
            path.moveTo(x0 - w, 0)
            n = 9
            for i in range(1, n):
                xx = x0 - w + 2 * w * i / n
                depth = (22 + rng.uniform(-6, 10)) * math.sin(math.pi * i / n) * u
                path.lineTo(xx, -depth)
            path.lineTo(x0 + w, 0)
            path.close()
            c.drawPath(path, fill(col(flat or PIT, 0.95)))
            # raised slabs tilted up at the rim
            for side in (-1, 1):
                for j in range(3):
                    cxs = x0 + side * (w * 0.55 + j * 22 * size)
                    h = (14 - j * 3) * u
                    tilt = side * (8 + j * 3)
                    p2 = skia.Path()
                    p2.moveTo(cxs - 12, 0)
                    p2.lineTo(cxs - 12 + tilt * 0.3, h)
                    p2.lineTo(cxs + 12 + tilt, h * 0.7)
                    p2.lineTo(cxs + 12, 0)
                    p2.close()
                    c.drawPath(p2, fill(col(flat or SLAB)))
                    c.drawPath(p2, stroke(col(flat or LINE), 2))
            # long cracks that stay
            rng2 = np.random.default_rng(seed + 32)
            for i in range(12):
                side = -1 if i % 2 else 1
                x, pts = x0 + side * w * 0.6, [(x0 + side * w * 0.6, 0)]
                for j in range(5):
                    x += side * rng2.uniform(18, 50) * u * (0.6 if snow else 1.0)
                    pts.append((x, -rng2.uniform(0, 26) * (j + 1) * 0.35))
                polyline(c, pts, stroke(col(flat or CRACK, 0.85), 2.4))

    def draw_hp(self, c, vt):
        if not self.hp:
            return
        W, H, s = self.W, self.H, self.s
        top = (0.16 if not self.wide else 0.13) * H + 45 * s
        bw, bh, gap = W * 0.40, 30 * s, W * 0.05
        for i, (who, name, color) in enumerate(self.hp):
            x0 = W / 2 - gap / 2 - bw if i == 0 else W / 2 + gap / 2
            hp = self.hp_at(who, vt) / 100
            lag = self.hp_at(who, vt, lag=0.45) / 100
            # shake the bar right after taking damage
            jit = 0
            for et, w, amt in self.damage:
                if w == who and 0 <= vt - et < 0.25 and amt > 0:
                    jit = 6 * s * math.sin((vt - et) * 120) * (1 - (vt - et) / 0.25)
            x0 += jit
            c.drawRoundRect(skia.Rect(x0 - 4 * s, top - 4 * s, x0 + bw + 4 * s, top + bh + 4 * s),
                            8 * s, 8 * s, fill(col("#1b1714", 0.85)))
            c.drawRect(skia.Rect(x0, top, x0 + bw, top + bh), fill(col("#3a302a")))
            # white "damage taken" lag bar, then the real bar
            if i == 0:
                c.drawRect(skia.Rect(x0 + bw * (1 - lag), top, x0 + bw, top + bh),
                           fill(col("#fff4d6")))
                c.drawRect(skia.Rect(x0 + bw * (1 - hp), top, x0 + bw, top + bh),
                           fill(col(color)))
            else:
                c.drawRect(skia.Rect(x0, top, x0 + bw * lag, top + bh), fill(col("#fff4d6")))
                c.drawRect(skia.Rect(x0, top, x0 + bw * hp, top + bh), fill(col(color)))
            c.drawRect(skia.Rect(x0, top, x0 + bw, top + bh * 0.35),
                       fill(col("#ffffff", 0.18)))
            label = f"{int(round(hp * 100))}"
            fw = self.font_small.measureText(label)
            lx = x0 + 10 * s if i == 0 else x0 + bw - fw - 10 * s
            c.drawString(label, lx + 1.5 * s, top + bh - 4.5 * s, self.font_small,
                         fill(col("#1b1714", 0.8)))
            c.drawString(label, lx, top + bh - 6 * s, self.font_small,
                         fill(col("#ffffff")))

    def broken_pieces(self, c, t, flat):
        for bt, who, J in self.breaks:
            if t < bt:
                continue
            st = self.f.tracks[who][1]
            spear = st.get("sword") == "spear"
            g, tip = (J["haf"] if spear else J["guard"]), J["tip"]
            dx, dy = tip[0] - g[0], tip[1] - g[1]
            L = math.hypot(dx, dy)
            ux, uy = dx / L, dy / L
            cut = (st.get("cut", 34) if spear else 34) * J["size"]
            p0 = (g[0] + ux * cut, g[1] + uy * cut)
            half = (L - cut) / 2
            x, y = (p0[0] + tip[0]) / 2, (p0[1] + tip[1]) / 2
            vx, vy, a, w = -J["facing"] * 50, 60, math.atan2(uy, ux), 7.0
            dt = 1 / 240
            tt = 0
            while tt < t - bt:
                vy -= 1100 * dt
                x += vx * dt
                y += vy * dt
                a += w * dt
                if y - abs(math.sin(a)) * half <= 1.5 and vy < 0:
                    y = 1.5 + abs(math.sin(a)) * half
                    vy = -vy * 0.25
                    vx *= 0.5
                    w *= 0.4
                    if abs(vy) < 40:
                        vy = 0
                        a += (round(a / math.pi) * math.pi - a) * 0.2
                tt += dt
            ex, ey = math.cos(a) * half, math.sin(a) * half
            if spear:
                S = J["size"]
                ca, sa = math.cos(a), math.sin(a)
                hl = st.get("head_len", 26) * S
                p1 = (x + ex, y + ey)
                hb = (p1[0] - ca * hl, p1[1] - sa * hl)
                c.drawLine(x - ex, y - ey, hb[0], hb[1], stroke(col(flat or "#1d1612"), 6.4 * S))
                c.drawLine(x - ex, y - ey, hb[0], hb[1], stroke(col(flat or st.get("wood", "#8a5a33")), 3.6 * S))
                draw_spear_head(c, hb, p1, ca, sa, -sa, ca, S, st, 1.0, flat)
                continue
            c.drawLine(x - ex, y - ey, x + ex, y + ey, stroke(col(flat or "#222222"), 5.2))
            c.drawLine(x - ex, y - ey, x + ex, y + ey, stroke(col(flat or "#e9eef2"), 2.6))

    def text_center(self, c, s, y, font, color, a=1.0, x=None):
        w = font.measureText(s)
        c.drawString(s, (x if x is not None else self.W / 2) - w / 2, y, font,
                     fill(col(color, a)))

    # ---------------------------------------------------- frame
    def draw_one(self, c, who, t, vt, flat):
        f = self.f
        tr, style = f.tracks[who]
        J = f.joints(who, t)
        if not flat:
            S = J["size"]
            sa = max(0.0, 0.28 - J["hip"][1] / 900)
            c.drawOval(skia.Rect(J["hip"][0] - 34 * S, -5, J["hip"][0] + 34 * S, 5),
                       fill(col("#3a2e22", sa)))
        self.ghosts(c, who, t, style, flat or style.get("ghost", "#888888"))
        tails = None
        if style.get("cloth"):     # simulated cloth and hair (cloth.py)
            import cloth
            if getattr(self, "cloth", None) is None:
                self.cloth = cloth.ClothSet(self)
            import bisect
            fi = bisect.bisect_right(self.frames, t) - 1
            cloth.draw_back(self, c, who, fi, J, style, flat)
            tails = cloth.hood_tails(self, who, fi)
        if tails is None and (style.get("band") or style.get("locks")):
            tails = self.tails(who, t)
        draw_fighter(c, J, style, flat=flat, tails=tails)
        if not flat:
            self.draw_wounds(c, who, J, vt, flat)
        if J["p"]["sheath"] < 0.5 and not style.get("unarmed"):
            self.blade_trail(c, who, t, "#ffffff" if flat else style.get("trail", "#ffffff"))

    def render_frame(self, c, i):
        f = self.f
        t = self.frames[i]
        vt = i / FPS
        self._vt = vt
        self._fi = i
        real_vt = vt
        fr = self.frozen(vt)
        if fr:
            vt = fr[0]        # effects hold too: blood hangs in the air
        cx, z = self.cams[i]
        shx, shy, punch = self.shake_punch(vt)
        z *= 1 + punch
        lift = self.lifts[i] if getattr(self, "lifts", None) else 0.0
        shy += lift * z
        W, H = self.W, self.H

        mode = "normal"
        self.impact_pt = None
        self.red_impact = False
        for et, k, d in self.fx:
            dtf = (real_vt - et) * FPS
            if (k in ("clash", "hit", "decap", "boom") and d.get("big") or k == "slam") and 0 <= dtf < 3:
                mode = "invert"
                if self.f.springy:
                    mode = "invert" if int(dtf) != 1 else "bw"
                    self.impact_pt = d.get("pt")
                self.red_impact = self.f.red_hits and k in ("hit", "decap")
            if k == "iai":
                if 0 <= dtf < 3:
                    mode = "white"
                elif 3 <= dtf < 16:
                    mode = "slash"
        dark = 0.0
        if self.slow_vt and self.iai_vt and self.slow_vt[0] <= vt < self.iai_vt:
            u = (vt - self.slow_vt[0]) / max(1e-3, self.iai_vt - self.slow_vt[0])
            dark = 0.35 * min(1, u * 2)
        if self.iai_vt and 0 <= real_vt - self.iai_vt < 2.0 and mode == "normal":
            dark = 0.35 * max(0, 1 - (real_vt - self.iai_vt - 0.27) / 1.2)
        for et, k, d in self.fx:
            if k == "charge" and 0 <= vt - et < d["dur"] + 0.6:
                u = (vt - et) / d["dur"]
                dark = max(dark, 0.3 * min(1, u) * min(1, (d["dur"] + 0.6 - (vt - et)) / 0.3))

        if mode == "white":
            c.clear(col("#ffffff"))
            return
        tilt = self.tilt(vt)
        c.save()
        if tilt:
            c.translate(W / 2, H / 2)
            c.rotate(tilt)
            k_ = 1 + abs(tilt) * 0.045
            c.scale(k_, k_)
            c.translate(-W / 2, -H / 2)
        sw_who, sg, _, _ = powers.stop_state(self, t)
        if sg > 0:
            c.saveLayer(None, powers.gray_paint(sg, cold=self.f.theme == "night"))
        fg = 0.0
        if fr:   # freeze-frame: drain the colour (the blood is drawn after, in colour)
            fg = min(1.0, (real_vt - fr[0]) / 0.12) * 0.92
            c.saveLayer(None, powers.gray_paint(fg))
        if mode in ("invert", "slash"):
            c.clear(col("#3a050b" if self.red_impact else "#0d0b10"))
        elif mode == "bw":
            c.clear(col("#f4f1ea"))
        elif lift:
            # crane: the backdrop moves less than the ground (parallax)
            c.clear(col("#5d7590" if f.theme == "fjord" else "#9cc6e4"))
            c.save()
            c.translate(0, lift * z * 0.3)
            self.background(c, cx, z, dark)
            c.restore()
        else:
            self.background(c, cx, z, dark)

        flat = "#f4f1ea" if mode in ("invert", "slash") else (
            ("#6e0a12" if self.red_impact else "#0d0b10") if mode == "bw" else None)
        c.save()
        c.translate(W / 2 - cx * z + shx, self.gy + shy)
        c.scale(z, -z)
        if f.terrain:
            import terrain
            terrain.ground_mask(self, c, t, flat)
            terrain.draw_props(self, c, t, flat)
        if f.scene:
            import norse
            norse.draw_world(self, c, t, flat)
        if self.impact_pt is not None:
            self.radial(c, self.impact_pt, flat, i)
        if not flat:
            for who in f.ids:
                J = f.joints(who, t)
                if J["p"].get("hidden") or (sg > 0 and who == sw_who):
                    continue
                S = J["size"]
                h = J["hip"][1]
                if h < -10:
                    continue        # falling into the valley: no ground under him
                sa = max(0.0, 0.28 - h / 900)
                c.drawOval(skia.Rect(J["hip"][0] - 34 * S, -5, J["hip"][0] + 34 * S, 5),
                           fill(col("#3a2e22", sa)))
        if f.terrain:
            import terrain
            e_ = terrain.edge_at(self, t)
            c.save()
            c.clipRect(skia.Rect(-1e5, -1e5, e_ if e_ is not None else 1e5, 1e5))
            self.draw_craters(c, vt, flat)
            c.restore()
        else:
            self.draw_craters(c, vt, flat)
        elements.draw_ground(self, c, t, flat)
        elements.draw_back(self, c, t, flat)
        if f.props:
            import ancient
            ancient.draw_props(self, c, t, flat)
        powers.draw_world(self, c, t, vt, flat)
        for who in f.ids:
            tr, style = f.tracks[who]
            if f.joints(who, t)["p"].get("hidden") or (sg > 0 and who == sw_who):
                continue
            if not flat and style.get("fast"):
                self.speed_lines(c, who, t, style["ghost"])
            jx, jy = self.jitter(who, i)
            c.save()
            c.translate(jx, jy)
            self.ghosts(c, who, t, style, flat or style.get("ghost", "#888888"))
            self.smear(c, who, i, t, style, flat)
            J = f.joints(who, t)
            tails = None
            if style.get("cloth"):     # simulated cloth and hair (cloth.py)
                import cloth
                if getattr(self, "cloth", None) is None:
                    self.cloth = cloth.ClothSet(self)
                cloth.draw_back(self, c, who, i, J, style, flat)
                tails = cloth.hood_tails(self, who, i)
            if tails is None and (style.get("band") or style.get("locks")):
                tails = self.tails(who, t)
            self.tassel(c, who, t, flat)
            if style.get("cloak"):
                import ancient
                ancient.cloak_layer(self, c, who, t, J, flat)
            draw_fighter(c, J, style, flat=flat, tails=tails)
            elements.decorate(self, c, who, J, style, t, flat)
            if f.chain is not None and who == f.chain_who:
                f.chain.draw(c, t, flat)
            if f.net is not None and who == f.net.who:
                f.net.draw(c, t, flat)
            if not flat:
                self.draw_wounds(c, who, J, vt, flat)
            if J["p"]["sheath"] < 0.5 and not style.get("unarmed"):
                self.blade_trail(c, who, t, "#ffffff" if flat else style.get("trail", "#ffffff"))
            c.restore()
        if f.loose:
            import chain
            for ls in f.loose.values():
                chain.draw_loose(c, ls, t, flat)
        self.broken_pieces(c, t, flat)
        self.shield_pieces(c, t, flat)
        self.head_piece(c, t, flat)
        if fg > 0:     # leave the gray layer: blood and wounds stay red
            c.restore()
            c.restore()
            c.saveLayer(None, None)
            c.save()
            c.translate(W / 2 - cx * z + shx, self.gy + shy)
            c.scale(z, -z)
            for who in f.ids:
                Jw = f.joints(who, t)
                if not Jw["p"].get("hidden"):
                    self.draw_wounds(c, who, Jw, vt, flat)
        self.neck_fountain(c, t, "#f4f1ea" if flat else None)
        self.draw_blood(c, vt, "#f4f1ea" if flat else None)
        self.draw_fx(c, vt)
        if f.drawn:
            self.weapons_over_sparks(c, t, vt, flat)
        elements.draw_front(self, c, t, flat)
        if f.scene:
            import norse
            norse.draw_front(self, c, t, flat)
            norse.draw_front_village(self, c, t, flat)
        if sg <= 0:
            powers.draw_front(self, c, t, vt, flat)
        c.restore()
        if sg > 0:
            c.restore()   # end of the gray layer: the one who stopped time stays in color
            c.save()
            c.translate(W / 2 - cx * z + shx, self.gy + shy)
            c.scale(z, -z)
            self.draw_one(c, sw_who, t, vt, flat)
            powers.draw_front(self, c, t, vt, flat)
            c.restore()
        powers.draw_screen(self, c, t, vt)

        if mode == "slash":
            y = self.gy - 95 * z
            u = min(1, ((vt - self.iai_vt) * FPS - 3) / 4)
            c.drawLine(-10, y + 30 * self.s, W * u, y - 30 * self.s,
                       stroke(col("#ff3b47"), 7 * self.s))
            c.drawLine(-10, y + 30 * self.s, W * u, y - 30 * self.s,
                       stroke(col("#ffffff"), 2.5 * self.s))
        elif self.iai_vt and 0 <= vt - self.iai_vt < 1.4:
            a = max(0, 1 - (vt - self.iai_vt - 0.27) / 1.1)
            y = self.gy - 95 * z
            c.drawLine(-10, y + 30 * self.s, W + 10, y - 30 * self.s,
                       stroke(col("#ff3b47", a * 0.8), 4 * self.s))
        for et, k, d in self.fx:   # twinkle star where the loser flew off
            if k == "twinkle" and 0 <= vt - et < 0.9:
                u = (vt - et) / 0.9
                r = 40 * self.s * math.sin(math.pi * u)
                self.star(c, W * 0.18, H * 0.27, r, 1.0, 4, 7, "#ffd84a")
        c.restore()   # end of camera tilt
        if fg > 0:
            c.restore()
        self.letterbox(c, real_vt, fr)
        if mode == "normal":
            self.overlay_text(c, real_vt)

    def letterbox(self, c, vt, fr):
        """Cinema bars for the big story moments (cam bars=True, freeze-frames)."""
        h = 0.0
        for a, b, kw in self.camev:
            if kw.get("bars") and a - 0.3 <= vt < b + 0.3:
                h = max(h, min(1, (vt - a + 0.3) / 0.3, (b + 0.3 - vt) / 0.3))
        for a, b, kw in self.freezes:
            if a <= vt:
                h = max(h, min(1, (vt - a) / 0.15) * (1 if vt < b + kw.get("bars_after", 99) else 0))
        if h <= 0:
            return
        bh = 0.085 * self.H * h
        c.drawRect(skia.Rect(0, 0, self.W, bh), fill(col("#000000")))
        c.drawRect(skia.Rect(0, self.H - bh, self.W, self.H), fill(col("#000000")))

    def overlay_text(self, c, vt):
        W, H, s = self.W, self.H, self.s
        top = (0.16 if not self.wide else 0.13) * H
        (left, lc), (right, rc) = self.f.title
        a = min(1, vt / 0.5)
        if getattr(self.f, "title_out", False) and self.banners:
            # the title leaves once the fight starts (clean frame for the action)
            bt = self.banners[0][0]
            a *= max(0.0, 1 - (vt - bt - 0.15) / 0.5)
        fb = self.font_mid if self.wide else self.font_big
        gap = fb.measureText(" vs ")
        wl, wr = fb.measureText(left), fb.measureText(right)
        if wl + gap + wr > W * 0.92:
            fb = skia.Font(typeface("ExtraBold"), fb.getSize() * W * 0.92 / (wl + gap + wr))
            gap = fb.measureText(" vs ")
            wl, wr = fb.measureText(left), fb.measureText(right)
        x0 = W / 2 - (wl + gap + wr) / 2
        c.drawString(left, x0, top, fb, fill(col(lc, a)))
        c.drawString(" vs ", x0 + wl, top, fb, fill(col("#b9b3d6" if self.f.theme == "night" else "#7d6f60", a)))
        c.drawString(right, x0 + wl + gap, top, fb, fill(col(rc, a)))
        self.draw_hp(c, vt)
        for bt, text in self.banners:
            u = vt - bt
            life = 0.62 if self.f.drawn else 1.0   # gone before the first clash
            if 0 <= u < life:
                sc = 1 + 1.2 * max(0, 1 - u / 0.12)
                a = min(1, u / 0.06) * min(1, (life - u) / 0.2)
                font = skia.Font(typeface("ExtraBold"), 150 * s * sc)
                y = self.gy - 0.30 * H
                self.text_center(c, text, y + 6 * s, font, "#1b1714", a * 0.6)
                self.text_center(c, text, y, font, "#ffcf3a", a)
        if self.win and vt >= self.win[0] and self.win[3]:
            # clean reveal: a slow fade and a short rise, a thin rule under it
            u = min(1, (vt - self.win[0]) / self.win[3])
            a = u * u * (3 - 2 * u)
            font = skia.Font(typeface("ExtraBold"), 92 * s)
            y = 0.30 * H + (1 - a) * 26 * s
            for ox, oy in ((-4, 0), (4, 0), (0, -4), (0, 6)):
                c.save()
                c.translate(ox * s, oy * s)
                self.text_center(c, self.win[1], y, font, "#141824", a * 0.85)
                c.restore()
            self.text_center(c, self.win[1], y, font, self.win[2], a)
            wl = 230 * s * a
            c.drawRect(skia.Rect(W / 2 - wl, y + 26 * s, W / 2 + wl, y + 31 * s), fill(col(self.win[2], a * 0.9)))
        elif self.win and vt >= self.win[0]:
            a = min(1, (vt - self.win[0]) / 0.3)
            sc = 1 + 0.4 * max(0, 1 - (vt - self.win[0]) / 0.15)
            font = skia.Font(typeface("ExtraBold"), 80 * s * sc)
            self.text_center(c, self.win[1], top + (200 if self.hp else 150) * s, font,
                             self.win[2], a)

    # ---------------------------------------------------- output
    def render(self, out, stills=None, still_times=()):
        W, H = self.W, self.H
        tmp = tempfile.mkdtemp()
        silent = os.path.join(tmp, "v.mp4")
        wav = os.path.join(tmp, "a.wav")
        dur = self.n / FPS
        mix = audio.mix(self.cues, dur, kit="edit" if self.f.springy else "classic")
        with wave.open(wav, "wb") as w:
            w.setnchannels(2)
            w.setsampwidth(2)
            w.setframerate(audio.SR)
            w.writeframes((np.clip(mix, -1, 1) * 32767).astype(np.int16).tobytes())
        proc = subprocess.Popen(
            ["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "rgba",
             "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-c:v", "libx264",
             "-preset", "medium", "-crf", "18", "-pix_fmt", "yuv420p", silent],
            stdin=subprocess.PIPE)
        surf = skia.Surface(W, H)
        still_frames = {int(round(st * FPS)) for st in still_times}
        for i in range(self.n):
            c = surf.getCanvas()
            self.render_frame(c, i)
            img = surf.makeImageSnapshot()
            proc.stdin.write(img.toarray(colorType=skia.kRGBA_8888_ColorType).tobytes())
            if stills and i in still_frames:
                img.save(os.path.join(stills, f"frame{i:05d}.png"))
        proc.stdin.close()
        proc.wait()
        subprocess.run(
            ["ffmpeg", "-y", "-v", "error", "-i", silent, "-i", wav, "-c:v", "copy",
             "-af", "loudnorm=I=-14:TP=-1.5:LRA=11", "-c:a", "aac", "-b:a", "192k",
             "-ar", "48000", "-shortest", out], check=True)
        return dur


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("out")
    ap.add_argument("--fight", default="power", choices=sorted(FIGHTS))
    ap.add_argument("--wide", action="store_true")
    ap.add_argument("--scale", type=float, default=1.0)
    ap.add_argument("--stills")
    ap.add_argument("--still-times", default="")
    ap.add_argument("--classic", action="store_true",
                    help="render without the hand-drawn layer (drawn=False)")
    a = ap.parse_args()
    r = Renderer(fight=a.fight, wide=a.wide, scale=a.scale, classic=a.classic)
    times = [float(x) for x in a.still_times.split(",") if x]
    if a.stills:
        os.makedirs(a.stills, exist_ok=True)
    dur = r.render(a.out, a.stills, times)
    print(f"wrote {a.out}: {dur:.1f}s, {r.n} frames")


if __name__ == "__main__":
    main()
