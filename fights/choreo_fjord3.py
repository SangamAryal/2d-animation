"""Fight 11 v3: "NINJA vs VIKING" in a snowy mountain village (director's cut).

v3 over v2 (Sangam's v2 review): the camera works every beat (cuts, push-ins,
crane up with the jumps, close-ups on faces, dutch angles on the big hits);
each phase is framed from the side of whoever is in control; the Viking is a
berserker (war horn, axe on shield, bites the rim, fists on shield) and the
ninja is smug and clever (a polite bow, blood flick, beckons him on, lures the
axe into the roof beam); the header title leaves as the fight starts.


Directed from Sangam's v1 notes (fight-story-direction skill). Momentum swings
twice, every attack answers the last one, and the set is used in the fight.

BEAT SHEET (story seconds; the video runs ~3 s longer with hitstops/slow-mo)
 0-4.6   SETUP      Viking struts across the ice, axe on his shoulder, laughs.
                    The ninja drops from the watchtower without a sound.  (even)
 4.6-8   FIRST BLOOD He swings big; the ninja slides under it and cuts him
                    twice. He looks at the blood.                       (ninja)
 8-18    SHIFT      Berserk roar. Three heavy blows drive the ninja back,
                    a shield bash throws him into a snowbank. He is hurt;
                    the Viking laughs and strolls in for the kill.      (viking)
 18-29   RECOVERY   Snow kicked into his eyes, up onto the hut roof, kunai,
                    the axe bites the roof beam, a cut over the top; the
                    ninja presses him back into the hut wall.           (ninja)
 29-38   CLIMAX     All-out spinning axe; two dodged, the third met on the
                    haft: the head flies off. Shield and fists, then the
                    finishing dash cut on the drop.                      (ninja)
 38-46   PAYOFF     He falls. Slow push on the ninja, blood flick, sheathe,
                    a glance back, NINJA WINS fades in, he walks off into
                    the snow and leaves the body behind.

Camera: medium-wide, always tracking; push-ins on the first blood, the rage,
the bash, the haft cut and the finish (see `cam` events).
"""
from rig import Track, pose
import choreo_fjord  # noqa: F401  (ninja/viking poses, styles)
import choreo_fjord2  # noqa: F401  (v2 poses)
from choreo_fjord import NINJA as NINJA0, VIKING as VIKING0
from norse import FUR, SASH

# weight and cloth (v3): the Viking is heavy (slow hips, long wind-ups, big
# landing squash, small knockback), the ninja is light and explosive; hood
# tails, sash tails, the pelt cape and a braid hang and swing (cloth.py)
NINJA = dict(NINJA0,
             weight=dict(mass=0.8, root=(62.0, 0.72, 56.0, 0.76), land=1.25, antic=(0.15, 20.0, 0.07)),
             cloth=[dict(kind="hood", n=6, seg=6.0, rest=(-0.85, -0.35), stiff=0.07),
                    dict(kind="hood", n=5, seg=6.0, rest=(-0.8, -0.65), stiff=0.06),
                    dict(kind="sash", n=3, seg=5.5, rest=(-0.45, -0.9), stiff=0.05, color=SASH, w=3.0)])
VIKING = dict(VIKING0,
              weight=dict(mass=1.6, root=(34.0, 0.8, 34.0, 0.84), land=1.6, antic=(0.22, 28.0, 0.15)),
              cloth=[dict(kind="cape", n=5, seg=10.0, rest=(-0.6, -1.0), stiff=0.12, drag=3.0,
                          color=FUR, w0=17.0, w1=9.0),
                     dict(kind="braid", n=5, seg=6.5, rest=(-0.45, -1.0), stiff=0.08, color=VIKING0["hair"], w=4.4)])

TOWER = 150            # watchtower x, platform at y = TOWER_H
TOWER_H = 300
HUT = dict(x0=1100, x1=1340, h=170)
BANK = dict(x=880, w=250, h=62)

# ---------------------------------------------------------------- v3 poses
pose("vk_bang_wind", "vk_guard", T=-10, H=-14, uab=100, fab=60, uaf=20, faf=-40, sw=-50)
pose("vk_bang", "vk_guard", T=16, H=4, uab=100, fab=60, uaf=105, faf=95, sw=95)   # axe on the shield
pose("vk_fist_wind", "vk_guard", T=-10, H=-16, uab=100, fab=60, uaf=20, faf=-30)
pose("vk_fist", "vk_guard", T=16, H=2, uab=100, fab=60, uaf=105, faf=100)        # fist on the shield
pose("vk_skyroar", "vk_roar", T=-30, H=-50)
pose("nj_bow", "nj_idle", T=36, H=38, uab=200, fab=170)                         # a polite, smug bow
pose("nj_beckon", "nj_guard", T=8, H=16, uab=95, fab=40)                         # palm up: come on
pose("nj_beckon2", "nj_guard", T=8, H=18, uab=95, fab=-25)                       # fingers curl in
pose("nj_flick", "nj_guard", T=14, H=10, uaf=150, faf=165, sw=200)              # blood flick


def build(drawn=True):
    T = {"A": Track(facing=-1), "B": Track(facing=1)}
    ev = []

    def E(t, kind, **kw):
        ev.append((t, kind, kw))

    X = {"A": 0.0, "B": 0.0}

    def A(t, name, x=None, e="io", **kw):
        X["A"] = x if x is not None else X["A"]
        T["A"].key(t, name, X["A"], e, **kw)

    def B(t, name, x=None, e="io", **kw):
        X["B"] = x if x is not None else X["B"]
        T["B"].key(t, name, X["B"], e, **kw)

    def stop(t, d):
        E(t, "hitstop", dur=d)

    def cam(t0, t1, who, zoom=1.45, dx=30, bars=False, ease=0.3, rate=0.09, pull=0.7, **kw):
        E(t0, "cam", until=t1, who=who, zoom=zoom, dx=dx, bars=bars, ease=ease, rate=rate, pull=pull, **kw)

    def punch(t, who, zoom=1.15, roll=0.0, d=0.45, **kw):
        """A fast push-in on an impact: in hard, out soft."""
        cam(t - 0.10, t + d, who, zoom=zoom, ease=0.07, ease_out=0.3, rate=0.35, pull=0.6, roll=roll, **kw)

    # =========================================================== 0-6 setup
    D = 1.1                     # the intro is 1.1 s longer than v2
    E(0.15, "horn", v=0.8)      # a war horn from the longhouse
    E(0.0, "frame", ids=["B", -200])
    E(1.4, "frame", ids=["B", TOWER - 170, TOWER + 170])     # wide: the tower and its shadow
    bx = -420
    B(0.0, "vk_swalk1", bx)
    for i in range(8):
        tt = 0.3 * (i + 1)
        bx += 58
        B(tt, "vk_swalk2" if i % 2 == 0 else "vk_swalk1", bx)
        E(tt, "step", who="B", v=0.9)
        E(tt, "stomp", x=bx, v=0.2)
    B(2.65, "vk_shoulder", bx + 8, "out")                    # bx = 44
    bx += 8
    # the berserker: axe on the shield twice, bites the rim, roars at the sky
    B(2.85, "vk_bang_wind", bx, "io")
    B(3.0, "vk_bang", bx, "snap")
    E(3.0, "shieldbang", v=0.8)
    B(3.16, "vk_bang_wind", bx, "back")
    B(3.3, "vk_bang", bx, "snap")
    E(3.3, "shieldbang", v=1.0)
    B(3.62, "vk_bite", bx, "io")
    B(3.9, "vk_bite", bx, "io", H=-10)
    B(4.12, "vk_skyroar", bx, "snap")
    E(4.12, "roar", v=1.0)
    B(4.4, "vk_skyroar", bx, "io", H=-56)
    # the ninja crouches on the tower platform the whole time, a dark shape
    A(0.0, "nj_perch", TOWER, air=TOWER_H)
    A(3.0 + D, "nj_perch", TOWER + 2, air=TOWER_H)
    A(3.18 + D, "nj_perch", TOWER, "back", air=TOWER_H - 6, sq=-0.14)
    A(3.34 + D, "jump_tuck", TOWER - 120, "out", air=TOWER_H + 50, rot=360, sheath=1, sw=150, grip=0)
    A(3.78 + D, "nj_perch", 330, "in", air=0, rot=360, sq=-0.16)
    E(3.32 + D, "swoosh", v=0.4)
    E(3.78 + D, "ground", x=330, v=0.15)
    E(3.78 + D, "snowburst", x=330, y=6, n=12, v=0.25, up=0.5)
    RN = dict(rot=360)
    # reveal: a hard cut up to the ninja on the tower, the camera rides the jump down
    cam(3.0 + D, 3.95 + D, "A", zoom=1.08, dx=0, pull=0.35, track_y=0.7, ease=0.35, ease_out=0.3, rate=0.08)   # the jump
    E(3.7 + D, "frame", ids=["A", "B"])
    # he turns, a little late: something landed behind him
    B(3.85 + D, "vk_shoulder", bx, "io", H=-6)
    B(4.05 + D, "vk_guard", bx - 10, "snap")
    E(4.05 + D, "ooh", v=0.5)
    bx -= 10
    # the ninja bows to him, smug and polite, then draws
    A(4.12 + D, "nj_rest", 334, "io", **RN)
    A(4.40 + D, "nj_bow", 334, "io", **RN)
    A(4.62 + D, "nj_bow", 334, "io", H=30, **RN)
    A(4.85 + D, "nj_reach_back", 332, "io", **RN)
    A(5.02 + D, "nj_draw", 330, "snap", **RN)
    E(4.98 + D, "draw", v=0.9)
    A(5.3 + D, "nj_guard", 330, "out", **RN)
    E(5.2 + D, "banner", text="FIGHT!")
    E(5.2 + D, "fight")
    B(4.55 + D, "vk_taunt", bx, "io")
    E(4.6 + D, "laugh", v=0.7)
    B(5.25 + D, "vk_guard", bx + 6, "io")
    bx += 6                                                  # 40
    ax = 330

    # =========================================================== 4.6-8 first blood
    # a big flat swing at head height; he slides under it and cuts twice
    s1 = 6.0 + D
    B(s1 - 0.62, "vk_side_wind", bx + 24, "io", T=-4, sq=0.03)
    E(s1 - 0.42, "step", who="B", v=0.9)
    B(s1 - 0.16, "vk_side_wind", bx + 40, "back", T=-20, sq=0.07)
    B(s1, "vk_side", bx + 80, "snap")                        # hip 120
    E(s1 - 0.06, "swoosh", v=1.1, heavy=True)
    A(s1 - 0.30, "crouch", ax + 6, "back", sq=-0.12, **RN)
    A(s1 - 0.12, "nj_slide", ax - 90, "snap", sw=300, **RN)
    E(s1 - 0.12, "skid", x=ax - 90, v=0.7)
    E(s1 - 0.10, "snowkick", by="A", on="B", tf=s1 + 0.1, blind=0.0, n=14)
    A(s1 + 0.06, "nj_slide", ax - 120, "out", sw=300, **RN)
    ax -= 120                                                # 210, hips 90 apart
    B(s1 + 0.30, "vk_side", bx + 86, "out", T=32, sw=-50, uaf=40, faf=-20)
    # cut 1: rising out of the slide, across his sword arm
    c1 = s1 + 0.30
    A(c1 - 0.10, "rise_wind", ax, "back", **RN)
    A(c1, "rise_cut", ax + 2, "snap", **RN)
    E(c1, "hit", by="A", on="B", limb=("sho", "elf", 0.6), v=1.0, dmg=0, blood=10)
    stop(c1, 0.06)
    B(c1 + 0.04, "vk_hurt", bx + 70, "snap", sw=-40, uaf=20, faf=-30)
    # cut 2: a flat cut across the thigh as he hops out
    c2 = c1 + 0.30
    A(c2 - 0.10, "side_wind", ax + 4, "back", **RN)
    A(c2, "side_cut", ax + 30, "snap", **RN)
    E(c2, "hit", by="A", on="B", limb=("hip", "knf", 0.5), v=1.1, dmg=0, blood=12, big=True)
    stop(c2, 0.08)
    B(c2 + 0.04, "vk_hurt", bx + 40, "snap", T=-24, sw=-40, uaf=20, faf=-30)
    E(c2 + 0.06, "ooh", v=0.7)
    cam(s1 - 0.25, c2 + 0.5, "A", zoom=1.2, dx=-40, pull=0.5, ease=0.15, rate=0.15)
    A(c2 + 0.30, "jump_tuck", ax + 110, "out", air=50, **RN)
    A(c2 + 0.52, "crouch", ax + 140, "in", sq=-0.1, **RN)
    E(c2 + 0.52, "ground", x=ax + 140, v=0.4)
    A(c2 + 0.85, "nj_guard", ax + 140, "io", **RN)
    ax += 140                                                # 350
    B(c2 + 0.40, "vk_hurt", bx - 10, "out")
    bx -= 10                                                 # 30
    # he looks down at the blood, then up. The ninja just waits.
    lk = c2 + 0.75
    B(lk, "vk_look", bx, "io")
    B(lk + 0.75, "vk_look", bx, "io", H=44)
    B(lk + 1.15, "vk_hurt", bx, "io", H=-10)
    B(lk + 1.8, "vk_hurt", bx, "io", H=-16)
    # close on the Viking looking at his own blood...
    # ...cut to the ninja: a flick of the blood, then two fingers: come on
    A(lk + 0.75, "nj_guard", ax, "io", **RN)
    A(lk + 0.95, "nj_flick", ax, "snap", **RN)
    E(lk + 0.95, "zip", v=0.45)
    A(lk + 1.2, "nj_guard", ax, "io", H=10, **RN)
    A(lk + 1.4, "nj_beckon", ax, "io", **RN)
    A(lk + 1.58, "nj_beckon2", ax, "snap", **RN)
    A(lk + 1.76, "nj_beckon", ax, "io", **RN)
    A(lk + 1.94, "nj_beckon2", ax, "snap", **RN)
    A(lk + 2.2, "nj_guard", ax, "io", H=16, **RN)

    # =========================================================== 8-18 momentum shift
    rg = lk + 2.25
    B(rg - 0.2, "vk_guard", bx, "back", sq=0.06)
    B(rg, "vk_roar", bx, "snap")
    E(rg, "rage", who="B")
    E(rg, "roar", v=1.4)
    E(rg, "radial", pt=(bx, 150))
    E(rg, "snowburst", x=bx, y=6, n=18, v=0.4, up=0.6)
    B(rg + 0.7, "vk_roar", bx - 4, "io", H=-38)
    cam(rg - 0.1, rg + 0.9, "B", zoom=1.22, dx=20, bars=True, pull=0.5, ease=0.12, rate=0.2)

    A(rg + 0.3, "nj_guard", ax + 6, "io", T=14, **RN)    # first step back
    ax += 6
    # charge
    ch = rg + 1.05
    for i in range(3):
        tt = ch + 0.2 * (i + 1)
        bx += 45
        B(tt, "vk_charge2" if i % 2 == 0 else "vk_charge1", bx)
        E(tt, "step", who="B", v=1.0)
        E(tt, "stomp", x=bx, v=0.3)
    E(ch + 0.1, "roar", v=0.6)                               # bx = 165
    # o1: overhead, blocked high; he is driven down and back
    o1 = ch + 1.05
    B(o1 - 0.55, "vk_over_wind", ax - 310, "io", T=-6, sq=0.03, uaf=30, faf=0, sw=-20)   # lifts it high first
    B(o1 - 0.16, "vk_over_wind", ax - 246, "back", T=-24, sq=0.07)
    B(o1, "vk_over", ax - 220, "snap", sw=55, uaf=60, faf=70)
    bx = ax - 300
    E(o1 - 0.05, "swoosh", v=1.1, heavy=True)
    A(o1 - 0.12, "block_high", ax, "io", **RN)
    A(o1 - 0.01, "block_high", ax - 4, "snap", **RN)
    E(o1, "clash", v=1.3, big=True)
    stop(o1, 0.08)
    # the onslaught is shot from behind his shoulder: he owns the frame
    punch(o1, "A", zoom=1.15)
    A(o1 + 0.22, "block_high", ax + 40, "out", T=-14, sq=-0.1, **RN)
    E(o1 + 0.14, "skid", x=ax + 40, v=0.7)
    ax += 40
    bx += 30
    B(o1 + 0.42, "vk_over", bx + 8, "out", T=24)
    # o2: flat, blocked mid; it knocks him off balance
    o2 = o1 + 0.9
    B(o2 - 0.46, "vk_side_wind", ax - 262, "io", T=-4, sq=0.03)
    E(o2 - 0.30, "step", who="B", v=0.9)
    B(o2 - 0.16, "vk_side_wind", ax - 256, "back", T=-20, sq=0.07)
    B(o2, "vk_side", ax - 235, "snap")
    bx = ax - 275
    E(o2 - 0.05, "swoosh", v=1.1, heavy=True)
    A(o2 - 0.10, "block_mid", ax, "io", **RN)
    A(o2 - 0.01, "block_mid", ax - 2, "snap", **RN)
    E(o2, "clash", v=1.4, big=True)
    stop(o2, 0.08)
    punch(o2, "A", zoom=1.18)
    A(o2 + 0.24, "stagger", ax + 60, "out", **RN)
    E(o2 + 0.16, "skid", x=ax + 60, v=0.8)
    ax += 60
    bx += 40
    B(o2 + 0.40, "vk_side", bx + 8, "out", T=22)
    # o3: overhead slam into the snow: he only just gets out of the way
    o3 = o2 + 0.9
    B(o3 - 0.48, "vk_over_wind", ax - 242, "io", T=-6, sq=0.03)
    B(o3 - 0.16, "vk_over_wind", ax - 236, "back", T=-26, sq=0.08)
    B(o3, "vk_slam", ax - 205, "snap")
    bx = ax - 245
    E(o3 - 0.05, "swoosh", v=1.2, heavy=True)
    A(o3 - 0.24, "nj_dodge", ax + 70, "out", uaf=215, faf=235, sw=250, **RN)
    E(o3, "slam", by="B", v=1.3)
    stop(o3, 0.06)
    bx += 40                                                 # 275
    A(o3 + 0.14, "crouch", ax + 85, "in", sq=-0.12, **RN)
    ax += 85                                                 # ~545
    B(o3 + 0.34, "vk_slam", bx + 4, "out", T=46, sq=-0.06)
    # o4: shield bash while he is still low: launched into the snowbank
    o4 = o3 + 0.72
    B(o4 - 0.34, "vk_bash_wind", bx + 20, "io", sq=-0.04)
    B(o4 - 0.13, "vk_bash_wind", bx + 30, "back", sq=-0.1)
    B(o4, "vk_bash", ax - 125, "snap")
    E(o4 - 0.04, "zip", v=0.9)
    A(o4 - 0.12, "nj_guard", ax, "io", T=30, **RN)
    E(o4, "hit", by="B", on="A", part="hab", v=1.5, dmg=0, big=True, nosolve=True)
    stop(o4, 0.10)
    bx = ax - 125
    A(o4 + 0.03, "recoil", ax + 25, "snap", **RN)
    A(o4 + 0.26, "tumble", ax + 180, "out", air=110, rot=0)
    A(o4 + 0.50, "nj_sprawl", BANK["x"] - 10, "in", air=26, rot=0)
    E(o4 + 0.50, "snowburst", x=BANK["x"] - 10, y=40, n=40, v=1.2, up=1.2)
    E(o4 + 0.50, "thud", v=1.2)
    E(o4 + 0.56, "ooh", v=0.8)
    RN = dict(rot=0)
    cam(o4 - 0.12, o4 + 0.9, "A", zoom=1.25, dx=-40, bars=True, pull=0.5, ease=0.1, ease_out=0.4, rate=0.3)
    B(o4 + 0.30, "vk_bash", bx + 6, "out", T=14)
    ax = BANK["x"] - 10
    # he lies there; the Viking laughs and strolls in, axe back on his shoulder
    B(o4 + 0.75, "vk_shoulder", bx, "io")
    B(o4 + 1.05, "vk_taunt", bx, "io")
    E(o4 + 1.05, "laugh", v=1.2)
    B(o4 + 1.4, "vk_taunt", bx, "io", H=-36)
    wk = o4 + 1.75
    for i in range(4):
        tt = wk + 0.42 * (i + 1)
        bx += 52
        B(tt, "vk_swalk2" if i % 2 == 0 else "vk_swalk1", bx)
        E(tt, "step", who="B", v=1.0)
    A(o4 + 1.6, "nj_sprawl", ax, "io", air=26, H=-50)
    A(wk + 0.5, "h_getup", ax - 20, "io", air=10)
    A(wk + 1.2, "nj_hurt", ax - 40, "io")
    E(wk + 1.2, "frame", ids=["A", "B"])
    A(wk + 1.6, "nj_hurt", ax - 42, "io", H=34)               # head hangs
    ax -= 42                                                 # ~828
    bank_t = wk + 3.5            # he has left the snowbank: it goes behind the fighters
    # bx ~ 640 by wk + 1.68

    # =========================================================== 18-29 recovery
    # the axe goes up for the kill; he sweeps snow into the Viking's eyes
    up = wk + 1.95
    B(up - 0.1, "vk_shoulder", bx + 6, "io")
    B(up + 0.25, "vk_over_wind", bx + 10, "back")
    bx += 10
    sk = up + 0.38
    A(sk - 0.12, "nj_hurt", ax, "back", T=40)
    A(sk, "nj_snowkick", ax - 10, "snap")
    E(sk, "snowkick", by="A", on="B", tf=sk + 0.12, blind=1.7, n=40)
    E(sk, "swoosh", v=0.7)
    B(sk + 0.13, "vk_wipe", bx - 20, "snap")
    E(sk + 0.14, "flinch", who="B", v=0.9)
    E(sk + 0.2, "roar", v=0.7)
    # the run for the hut: tracking the ninja, rising with his jump
    B(sk + 0.6, "vk_wipe", bx - 34, "io", H=30)
    bx -= 34
    # a blind flat swing at nothing; the ninja is already running for the hut
    B(sk + 0.95, "vk_side_wind", bx - 6, "back")
    B(sk + 1.2, "vk_side", bx + 30, "snap", uab=40, fab=-80)
    E(sk + 1.15, "swoosh", v=1.0, heavy=True)
    B(sk + 1.55, "vk_wipe", bx + 30, "io")
    bx += 30
    T["A"].face(sk + 0.28, 1)
    A(sk + 0.30, "crouch", ax + 10, "io", sq=-0.08)
    A(sk + 0.46, "run1", ax + 90, "io", T=34)
    E(sk + 0.46, "step", who="A", v=0.5)
    A(sk + 0.62, "run2", ax + 175, "io", T=34)
    E(sk + 0.62, "step", who="A", v=0.5)
    A(sk + 0.74, "crouch", ax + 215, "back", sq=-0.14)
    E(sk + 0.6, "frame", ids=["A", "B", HUT["x1"]])
    A(sk + 0.94, "jump_tuck", ax + 280, "out", air=HUT["h"] + 70, rot=-360)
    A(sk + 1.12, "crouch", HUT["x0"] + 100, "in", air=HUT["h"], rot=-360, sq=-0.12)
    E(sk + 1.12, "ground", x=HUT["x0"] + 100, v=0.4)
    E(sk + 1.12, "snowburst", x=HUT["x0"] + 100, y=HUT["h"] + 4, n=10, v=0.3, up=0.5)
    ax = HUT["x0"] + 100                                     # 1200 on the roof
    RN = dict(rot=-360, air=HUT["h"])
    T["A"].face(sk + 1.3, -1)
    A(sk + 1.4, "nj_guard", ax - 4, "io", **RN)
    A(sk + 1.52, "nj_beckon", ax - 4, "io", **RN)
    A(sk + 1.66, "nj_beckon2", ax - 4, "snap", **RN)
    A(sk + 1.8, "nj_beckon", ax - 4, "io", **RN)
    A(sk + 1.94, "nj_beckon2", ax - 4, "snap", **RN)
    A(sk + 2.15, "nj_guard", ax - 4, "io", H=14, **RN)
    # he clears his eyes and comes for the hut
    ce = sk + 2.15
    B(ce, "vk_roar", bx, "snap")
    E(ce, "roar", v=1.0)
    for i in range(3):
        tt = ce + 0.35 + 0.3 * (i + 1)
        bx += 60
        B(tt, "vk_walk1" if i % 2 == 0 else "vk_walk2", bx)
        E(tt, "step", who="B", v=0.9)
    # two kunai from the roof as he comes
    k1 = ce + 0.55
    A(k1 - 0.18, "nj_throw_wind", ax - 2, "back", **RN)
    A(k1, "nj_throw", ax - 6, "snap", **RN)
    E(k1, "kunai", who="A", on="B", tf=k1 + 0.16, at="armb", u=0.5, blood=8)
    E(k1 + 0.16, "flinch", who="B", v=0.7)
    k2 = k1 + 0.42
    A(k2 - 0.16, "nj_throw_wind", ax - 4, "back", **RN)
    A(k2, "nj_throw", ax - 8, "snap", **RN)
    E(k2, "kunai", who="A", on="B", tf=k2 + 0.14, at="thigh", u=0.4, blood=10)
    E(k2 + 0.14, "flinch", who="B", v=0.9)
    A(k2 + 0.3, "nj_guard", ax - 6, "io", **RN)
    ax -= 6
    # bx ~ 816; the axe goes for his feet and bites the roof beam
    bt = ce + 1.95
    B(bt - 0.6, "vk_over_wind", HUT["x0"] - 160, "io", T=-6, sq=0.03)
    B(bt - 0.16, "vk_over_wind", HUT["x0"] - 150, "back", T=-24, sq=0.07)
    B(bt, "vk_stuck", HUT["x0"] - 125, "snap", sw=108)
    bx = HUT["x0"] - 125
    E(bt - 0.05, "swoosh", v=1.2, heavy=True)
    E(bt, "wallhit", by="B", x=HUT["x0"] - 10, y=HUT["h"] - 30, v=1.2)
    E(bt, "snowburst", x=HUT["x0"] + 10, y=HUT["h"], n=16, v=0.5, up=0.4)
    stop(bt, 0.08)
    # he jumps up off the roof, over the Viking, and cuts him on the way down
    A(bt - 0.22, "crouch", ax, "back", sq=-0.16, **RN)
    A(bt - 0.04, "jump_tuck", ax - 60, "out", air=HUT["h"] + 140, rot=-360, sw=-110, grip=1)
    E(bt - 0.06, "swoosh", v=0.8)
    T["A"].face(bt + 0.2, -1)
    fc = bt + 0.36
    A(fc - 0.08, "nj_air_slash_wind", bx + 40, "io", rot=-360 + 30, air=230)
    A(fc, "nj_flip_cut", bx + 40, "snap", rot=-360, air=120, sw=172)
    E(fc, "hit", by="A", on="B", v=1.2, dmg=0, big=True)
    stop(fc, 0.08)
    E(fc + 0.04, "ooh", v=1.0)
    B(fc + 0.02, "vk_stuck", bx + 4, "snap", T=30, H=10)
    A(fc + 0.32, "crouch", bx - 240, "in", rot=-360, air=0, sq=-0.14)
    E(fc + 0.32, "ground", x=bx - 240, v=0.6)
    E(fc + 0.32, "snowburst", x=bx - 240, y=6, n=12, v=0.4, up=0.6)
    RN = dict(rot=-360)
    T["A"].face(fc + 0.36, 1)
    ax = bx - 240
    A(fc + 0.62, "nj_guard", ax, "io", **RN)
    cam(bt - 0.4, fc + 0.5, "B", zoom=1.12, dx=-40, pull=0.4, ease=0.25, rate=0.12)
    punch(fc, "A", zoom=1.2)
    # he wrenches the axe free and turns, bleeding
    B(fc + 0.45, "vk_wrench", bx - 6, "back")
    B(fc + 0.8, "vk_wrench", bx - 26, "snap", sw=60)
    E(fc + 0.8, "wallchop", v=0.5)
    T["B"].face(fc + 0.95, -1)
    B(fc + 1.1, "vk_guard", bx - 40, "io")
    bx -= 40                                                 # 935
    # now the ninja presses: three fast cuts walk him back into the hut wall
    pr = fc + 1.45
    A(pr - 0.3, "nj_guard", bx - 230, "io", **RN)
    ax = bx - 230
    for i, (w_, s_, kind) in enumerate((("high_wind", "high_cut", "shield"),
                                         ("side_wind", "h_low_cut", "thigh"),
                                         ("rise_wind", "rise_cut", "shield"))):
        cc = pr + 0.42 * i
        ax += 45
        bx += 35
        A(cc - 0.14, w_, ax - 10, "back", **RN)
        A(cc, s_, ax + 40 + (35 if kind == "thigh" else 0), "snap", **dict(RN, **({"sw": 90, "uaf": 105, "faf": 95} if i == 0 else {})))
        E(cc - 0.04, "swoosh", v=0.9)
        B(cc - 0.12, "vk_walk1" if i % 2 == 0 else "vk_walk2", bx - 10, "io")
        if kind == "shield":
            B(cc - 0.02, "vk_shield_up" if i == 0 else "vk_guard", bx, "snap",
              **({} if i == 0 else dict(uab=150, fab=110, T=18)))
            E(cc, "shieldhit", by="A", on="B", v=1.0 + 0.1 * i)
            stop(cc, 0.05)
        else:
            B(cc + 0.03, "vk_hurt", bx + 6, "snap")
            E(cc, "hit", by="A", on="B", limb=("hip", "knb", 0.55), v=1.1, dmg=0, blood=12)
            stop(cc, 0.07)
            punch(cc, "B", zoom=1.1)
        A(cc + 0.16, "nj_guard", ax - 10, "out", **RN)
    ax -= 10
    # his back hits the hut: snow slides off the roof onto him
    wl = pr + 1.3
    B(wl, "vk_wall", HUT["x0"] - 40, "snap")
    bx = HUT["x0"] - 40
    E(wl, "thud", v=1.0)
    E(wl + 0.05, "snowburst", x=HUT["x0"] - 20, y=HUT["h"] - 10, n=26, v=0.6, up=0.2)
    B(wl + 0.6, "vk_hurt", bx - 10, "io", H=-24)
    A(wl + 0.2, "nj_guard", ax - 10, "io", H=10, **RN)
    ax -= 10
    B(wl + 1.0, "vk_guard", bx - 20, "io")
    bx -= 20                                                 # 1040

    # =========================================================== 29-38 climax
    # all-out: he spins the axe round and round, driving forward
    ao = wl + 1.35
    B(ao, "vk_roar", bx, "snap")
    E(ao, "roar", v=1.5)
    E(ao, "radial", pt=(bx, 150))
    E(ao, "frame", ids=["A", "B"])
    cam(ao - 0.1, ao + 0.75, "B", zoom=1.2, dx=10, pull=0.5, bars=True, ease=0.12, rate=0.2)
    A(ao + 0.25, "nj_guard", ax - 20, "io", **RN)
    ax -= 20                                                 # bx-ax ~ 240
    sp_ts = [ao + 0.95, ao + 1.6, ao + 2.25]
    for i, sp in enumerate(sp_ts):
        bx -= 40
        T["B"].face(sp - 0.32, 1)                            # turns his back: the spin
        B(sp - 0.32, "vk_side_wind", bx + 20, "io", sw=-60)
        T["B"].face(sp - 0.2, -1)
        B(sp - 0.14, "vk_side_wind", bx + 6, "io")
        B(sp, "vk_side", bx - 30 - (35 if i == 2 else 0), "snap", **({"sw": 150} if i == 2 else {}))
        E(sp - 0.06, "swoosh", v=1.2, heavy=True)
        E(sp - 0.30, "swoosh", v=0.7, heavy=True)
        E(sp - 0.3, "step", who="B", v=1.0)
        if i == 0:      # hop back out of reach
            A(sp - 0.26, "nj_dodge", ax - 120, "out", uaf=215, faf=235, sw=250, **RN)
            A(sp + 0.22, "nj_guard", ax - 110, "out", sw=150, uaf=150, faf=120, **RN)   # low guard under the spin
            ax -= 110
        elif i == 1:    # duck flat under it
            A(sp - 0.24, "crouch", ax - 60, "snap", T=82, H=66, sq=-0.22, uaf=200, faf=230, sw=250, **RN)
            A(sp + 0.22, "nj_guard", ax - 60, "out", sw=150, uaf=150, faf=120, **RN)
            ax -= 60
        else:           # step in and cut the haft as it comes round
            A(sp - 0.16, "rise_wind", ax - 10, "back", **RN)
            A(sp - 0.01, "high_cut", ax + 20, "snap", **RN)
            E(sp, "clash", v=1.6, big=True)
            E(sp + 0.01, "axehead", by="B", vx=-260, vy=520, spin=1100)
            stop(sp, 0.14)
            E(sp - 0.25, "slowmo", a0=sp - 0.25, a1=sp + 0.08, rate=0.3)
            cam(sp - 0.3, sp + 0.6, "A", zoom=1.35, dx=60, pull=0.4, bars=True, ease=0.15, ease_out=0.35, rate=0.25)
            B(sp + 0.02, "vk_side", bx - 34, "snap", haft=1)
            A(sp + 0.25, "nj_guard", ax + 10, "out", **RN)
            ax += 10
            hc = sp
        B(sp + 0.24, "vk_side", bx - 36, "out", T=18, **({"haft": 1} if i == 2 else {}))
    # he stares at the stick in his hand (close-up)...
    B(hc + 0.55, "vk_stare", bx - 30, "io", haft=1)
    B(hc + 1.2, "vk_stare", bx - 30, "io", H=20, haft=1)
    E(hc + 0.6, "ooh", v=0.6)
    # ...and the ninja beckons him on again
    A(hc + 1.0, "nj_guard", ax, "io", H=12, **RN)
    A(hc + 1.12, "nj_beckon", ax, "io", **RN)
    A(hc + 1.26, "nj_beckon2", ax, "snap", **RN)
    A(hc + 1.4, "nj_beckon", ax, "io", **RN)
    A(hc + 1.6, "nj_guard", ax, "io", H=14, **RN)
    # throws it away, comes on with the shield and his fist
    tw = hc + 1.5
    B(tw, "vk_rip_out", bx - 30, "snap", haft=1, nosw=1)
    E(tw, "zip", v=0.6)
    E(tw + 0.05, "roar", v=1.0)
    bx -= 30
    # fist on the shield: he wants it with his hands now
    B(tw + 0.22, "vk_fist_wind", bx, "io", nosw=1)
    B(tw + 0.34, "vk_fist", bx, "snap", nosw=1)
    E(tw + 0.34, "shieldbang", v=0.9)
    B(tw + 0.46, "vk_fist_wind", bx, "back", nosw=1)
    B(tw + 0.58, "vk_fist", bx, "snap", nosw=1)
    E(tw + 0.58, "shieldbang", v=1.1)
    sb = tw + 0.95
    B(sb - 0.22, "vk_bash_wind", bx, "back", nosw=1)
    B(sb, "vk_bash", ax + 140, "snap", nosw=1)
    E(sb - 0.04, "zip", v=0.8)
    A(sb - 0.18, "nj_dodge", ax - 70, "out", **RN)               # sways out of it
    A(sb + 0.2, "nj_guard", ax - 60, "out", **RN)
    ax -= 60
    bx = ax + 140
    pu = sb + 0.6
    B(pu - 0.2, "vk_punch_wind", bx, "back", nosw=1)
    B(pu, "vk_punch", bx - 40, "snap", nosw=1)
    E(pu - 0.03, "swoosh", v=0.7)
    # under the punch: a cut across the punching... no: across the ribs, past him
    A(pu - 0.14, "crouch", ax, "back", sq=-0.14, **RN)
    A(pu - 0.02, "duck_cut", bx - 125, "snap", **RN)
    E(pu - 0.02, "skid", x=bx - 60, v=0.7)
    E(pu + 0.03, "pass", dur=0.3)
    E(pu, "hit", by="A", on="B", limb=("hip", "neck", 0.35), v=1.2, dmg=0, blood=14, big=True)
    stop(pu, 0.08)
    punch(pu, "B", zoom=1.15)
    A(pu + 0.22, "duck_cut", bx + 150, "out", **RN)
    B(pu + 0.05, "vk_hurt", bx - 30, "snap", nosw=1)
    bx -= 30
    T["A"].face(pu + 0.3, -1)
    A(pu + 0.5, "crouch", bx + 200, "io", sq=-0.1, **RN)
    ax = bx + 200
    T["B"].face(pu + 0.75, 1)
    B(pu + 0.85, "vk_hurt", bx + 4, "io", nosw=1, H=-20)
    # the finish: a dash cut through the neck on the song drop
    tk = pu + 1.45
    B(tk - 0.4, "vk_roar", bx + 6, "io", nosw=1)
    B(tk - 0.15, "vk_punch_wind", bx + 10, "back", nosw=1)
    E(tk - 0.30, "slowmo", a0=tk - 0.30, a1=tk + 0.06, rate=0.3)
    cam(tk - 0.45, tk + 0.45, "A", zoom=1.4, dx=60, pull=0.5, bars=True, ease=0.15, ease_out=0.4, rate=0.3)
    A(tk - 0.4, "nj_guard", ax, "io", **RN)
    A(tk - 0.16, "iai_deep", ax + 4, "back", sw=60, uaf=150, faf=100)
    A(tk - 0.04, "nj_dash_cut", bx + 150, "snap", air=30, uaf=200, faf=180, sw=-40)
    A(tk, "nj_dash_cut", bx + 95, "lin", air=34)
    A(tk + 0.10, "nj_dash_cut", bx - 130, "out", air=0, uaf=110, faf=110, sw=120)
    E(tk - 0.01, "iai", v=1.0)
    E(tk, "decap", by="A", who="B")
    E(tk + 0.01, "kill", song=True)
    E(tk + 0.10, "wow", v=1.0)
    stop(tk, 0.10)
    B(tk, "vk_punch_wind", bx + 10, "io", headless=1, nosw=1)
    E(1.0, "song", name="song_after_dark", drop=30.85, drop_at=tk, duck_at=tk - 1.6,
      pre=0.30, duck=0.10, post=0.95)
    ax = bx - 130

    # =========================================================== 38-46 payoff
    B(tk + 0.5, "vk_kneel", bx + 4, "out", headless=1, nosw=1)
    B(tk + 1.15, "fallen", bx + 60, "in", headless=1, nosw=1)
    E(tk + 1.15, "thud", v=1.2)
    E(tk + 1.15, "snowburst", x=bx + 60, y=10, n=34, v=1.0, up=0.7)
    A(tk + 0.35, "nj_after", ax - 8, "out", **RN)
    A(tk + 1.3, "nj_after", ax - 8, "io", H=10, **RN)       # doesn't even look
    A(tk + 1.7, "sw_chiburi", ax - 8, "snap", **RN)
    E(tk + 1.7, "zip", v=0.5)
    A(tk + 2.15, "nj_sheathe", ax - 6, "io", **RN)
    A(tk + 2.45, "nj_idle", ax - 6, "snap", **RN)
    E(tk + 2.45, "sheathe", v=1.0)
    E(tk + 0.3, "frame", ids=["A", bx + 60, bx + 180])
    # slow push on the winner, title fades in clean
    E(tk + 1.4, "cam", until=tk + 4.3, who="A", zoom=1.45, dx=0, pull=0.7, lift=20, ease=1.4, ease_out=0.6, rate=0.025)
    E(tk + 2.9, "winner", name="NINJA WINS", color="#f4f7fa", fade=0.9)
    # a glance back over the shoulder at the body
    T["A"].face(tk + 3.3, 1)
    A(tk + 3.3, "nj_idle", ax - 6, "io", H=-16, **RN)
    A(tk + 3.9, "nj_idle", ax - 6, "io", H=4, **RN)
    T["A"].face(tk + 4.3, -1)
    # and walks away into the snow; the body stays
    E(tk + 4.4, "frame", ids=[bx + 60, bx - 160])
    wa = tk + 4.6
    x_ = ax - 6
    for i in range(9):
        tt = wa + 0.38 * i
        x_ -= 50
        A(tt, "nj_walk1" if i % 2 == 0 else "nj_walk2", x_, "io", **RN)
        E(tt, "step", who="A", v=0.3)
    end = wa + 0.38 * 9 + 0.4
    B(end, "fallen", bx + 60, "io", headless=1, nosw=1)
    return dict(fighters=[("B", T["B"], VIKING), ("A", T["A"], NINJA)], events=ev, end=end,
                title=(("NINJA", "#232a40"), ("VIKING", "#a8242c")),
                springy=True, fluid=True, drawn=drawn, theme="fjord", red_hits=True,
                scene=dict(tower=dict(x=TOWER, h=TOWER_H), hut=HUT, bank=dict(BANK, front_until=bank_t), step_snow=True),
                clear_hands=24, title_out=True)
