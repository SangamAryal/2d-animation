"""Fight 11: "NINJA vs VIKING" on a snowy fjord beach by a timber palisade.

NINJA (shinobi): indigo hood and jacket, red sash and hood tails, ninjato on
the back, kunai, smoke bombs; fast, light, uses the palisade to wall-run.
VIKING (berserker): bear-pelt hood, braided ginger beard, green wool tunic,
painted round shield, bearded axe (skeggox); slow, huge, shrugs hits off.
Gear notes: norse.py.
"""
from rig import Track, pose
import choreo_ambush  # noqa: F401  (shared poses)
import choreo_knight  # noqa: F401
from norse import SASH

WALL = -430            # face of the palisade (the wall lies to its left)

NINJA = dict(name="NINJA", kit="ninja", body="#232a40", back="#3d4769", band=SASH, skin="#d9a77c",
             sword="ninjato", blade=56, steel="#eef2f6", ghost="#4a557a", trail="#e6ecff",
             limb=8.0, size=0.94, springs={"sw": (70, 0.6)})
VIKING = dict(name="VIKING", kit="viking", head=1.1, body="#d39a6e", back="#b07a52", outline="#1a1410",
              hair="#c9702a", sword="axe", axe_kind="bearded", blade=84, butt=8,
              head_len=30, head_w=24, wood="#7a5232", steel="#c9ced4",
              shield="aspis", shield_paint="viking", paint=("#a8242c", "#eadcc0"),
              ghost="#d08a5a", trail="#ffe6da", limb=10.0, torso=1.2, size=1.14,
              springs={"sw": (55, 0.62)})

# ---------------------------------------------------------------- viking
pose("vk_rest", T=2, H=0, uaf=165, faf=140, sw=150, grip=0, uab=150, fab=80,
     thf=165, shf=180, thb=195, shb=184)
pose("vk_guard", T=12, H=6, uaf=150, faf=40, sw=30, grip=0, uab=165, fab=100,
     thf=140, shf=184, thb=222, shb=200)
pose("vk_over_wind", T=-14, H=-6, uaf=-10, faf=-40, sw=-70, grip=0, uab=120, fab=60,
     thf=150, shf=182, thb=214, shb=196, sq=0.05)
pose("vk_over", T=30, H=18, uaf=110, faf=130, sw=150, grip=0, uab=150, fab=110,
     thf=116, shf=176, thb=238, shb=228, sq=-0.05)
pose("vk_roar", T=-20, H=-30, uaf=60, faf=-10, sw=-20, grip=0, uab=60, fab=20,
     thf=140, shf=182, thb=220, shb=200)
pose("vk_bite", "vk_guard", T=4, H=-4, uab=40, fab=-60)

# ---------------------------------------------------------------- ninja
pose("nj_guard", T=22, H=12, uaf=125, faf=70, sw=78, grip=0, uab=215, fab=160,
     thf=128, shf=186, thb=236, shb=214, sq=-0.04)
pose("nj_crouch", T=40, H=30, uaf=130, faf=95, sw=100, grip=0, uab=230, fab=200,
     thf=100, shf=190, thb=250, shb=262, sq=-0.1)
pose("nj_rest", T=6, H=2, uaf=170, faf=150, sw=150, grip=0, uab=190, fab=170,
     thf=160, shf=182, thb=198, shb=186, sheath=1)
pose("nj_wallrun", T=18, H=24, uaf=230, faf=200, sw=250, grip=0, uab=110, fab=60,
     thf=128, shf=196, thb=222, shb=205)
pose("nj_air_slash_wind", T=-10, H=-10, uaf=-20, faf=-60, sw=-100, grip=0, uab=200, fab=170,
     thf=100, shf=200, thb=150, shb=230)



# more ninja poses
pose("nj_perch", T=34, H=20, uaf=150, faf=110, sw=150, grip=0, uab=200, fab=160,
     thf=95, shf=195, thb=240, shb=262, sheath=1, sq=-0.08)
pose("nj_reach_back", T=10, H=4, uaf=-20, faf=-150, sw=-30, grip=0, uab=200, fab=170,
     thf=140, shf=184, thb=220, shb=200, sheath=1)
pose("nj_draw", T=4, H=2, uaf=-10, faf=40, sw=-60, grip=0, uab=210, fab=170,
     thf=140, shf=184, thb=220, shb=200)
pose("nj_throw_wind", "nj_guard", T=6, uab=260, fab=320, sw=70)
pose("nj_throw", "nj_guard", T=30, H=16, uab=80, fab=86, sw=95, uaf=150, faf=110,
     thf=116, shf=180, thb=240, shb=222)
pose("nj_dodge", T=-26, H=-20, uaf=160, faf=110, sw=70, grip=0, uab=230, fab=200,
     thf=150, shf=184, thb=200, shb=200)
pose("nj_slump", T=-20, H=-10, uaf=170, faf=150, sw=120, grip=0, uab=200, fab=180,
     thf=80, shf=150, thb=100, shb=170, sq=-0.06)
pose("nj_flip_cut", T=40, H=30, uaf=130, faf=150, sw=150, grip=1,
     thf=100, shf=200, thb=150, shb=230)
pose("nj_kneel", T=24, H=14, uaf=170, faf=150, sw=150, grip=0, uab=210, fab=180,
     thf=100, shf=185, thb=160, shb=265, nosw=1)
pose("nj_bomb", T=34, H=24, uaf=140, faf=110, sw=150, grip=0, uab=100, fab=170,
     thf=100, shf=185, thb=160, shb=265, nosw=1)
pose("nj_dash_cut", T=40, H=30, uaf=60, faf=45, sw=75, grip=0, uab=230, fab=250,
     thf=100, shf=165, thb=252, shb=268)
pose("nj_after", T=30, H=22, uaf=120, faf=130, sw=165, grip=0, uab=230, fab=250,
     thf=110, shf=172, thb=245, shb=250)
pose("nj_sheathe", T=8, H=4, uaf=-15, faf=-150, sw=-170, grip=0, uab=200, fab=170,
     thf=150, shf=182, thb=212, shb=196)
pose("nj_idle", T=6, H=4, uaf=170, faf=150, sw=150, grip=0, uab=195, fab=170,
     thf=158, shf=182, thb=202, shb=188, sheath=1)

# more viking poses
pose("vk_walk1", "vk_guard", thf=160, shf=186, thb=200, shb=212)
pose("vk_walk2", "vk_guard", thf=200, shf=188, thb=162, shb=176)
pose("vk_rwalk1", "vk_rest", thf=162, shf=186, thb=200, shb=212)
pose("vk_rwalk2", "vk_rest", thf=200, shf=188, thb=162, shb=176)
pose("vk_shield_up", "vk_guard", T=0, H=-2, uab=95, fab=10, uaf=165, faf=110, sw=60)
pose("vk_laugh", "vk_rest", T=-14, H=-34, uab=150, fab=110)
pose("vk_rip", "vk_rest", T=6, H=12, uab=60, fab=110, uaf=150, faf=120, sw=120)
pose("vk_rip_out", "vk_rest", T=-6, H=0, uab=230, fab=250, uaf=150, faf=120, sw=120)
pose("vk_side_wind", T=-10, H=0, uaf=228, faf=-30, sw=-95, grip=0, uab=120, fab=50,
     thf=150, shf=180, thb=212, shb=196)
pose("vk_side", T=24, H=15, uaf=100, faf=95, sw=95, grip=0, uab=160, fab=100,
     thf=122, shf=178, thb=236, shb=220)
pose("vk_hook_wind", T=22, H=16, uaf=195, faf=225, sw=228, grip=0, uab=125, fab=50,
     thf=130, shf=178, thb=230, shb=212)
pose("vk_hook", T=20, H=10, uaf=105, faf=105, sw=125, grip=0, uab=140, fab=70,
     thf=150, shf=180, thb=205, shb=192)
pose("vk_yank", T=-24, H=-14, uaf=170, faf=120, sw=-20, grip=0, uab=110, fab=40,
     thf=165, shf=188, thb=200, shb=180)
pose("vk_kick_wind", T=-10, H=-4, uaf=150, faf=60, sw=40, grip=0, uab=110, fab=40,
     thf=60, shf=200, thb=185, shb=182)
pose("vk_kick", T=-28, H=-12, uaf=150, faf=70, sw=50, grip=0, uab=110, fab=40,
     thf=88, shf=92, thb=190, shb=184)
pose("vk_rise", T=-8, H=-6, uaf=40, faf=40, sw=20, grip=0, uab=140, fab=80,
     thf=150, shf=180, thb=205, shb=192)
pose("vk_bash_wind", T=-10, H=-4, uaf=210, faf=200, sw=0, grip=0, uab=185, fab=95,
     thf=150, shf=182, thb=212, shb=196)
pose("vk_bash", T=32, H=22, uaf=200, faf=190, sw=20, grip=0, uab=82, fab=72,
     thf=108, shf=172, thb=244, shb=256)
pose("vk_charge1", T=30, H=14, uaf=170, faf=120, sw=60, grip=0, uab=95, fab=70,
     thf=110, shf=170, thb=228, shb=280)
pose("vk_charge2", "vk_charge1", thf=212, shf=272, thb=126, shb=180)
pose("vk_stuck", T=40, H=26, uaf=95, faf=95, sw=95, grip=0, uab=160, fab=100,
     thf=118, shf=176, thb=238, shb=228)
pose("vk_wrench", T=-18, H=-10, uaf=110, faf=110, sw=100, grip=0, uab=220, fab=200,
     thf=150, shf=182, thb=212, shb=196)
pose("vk_hurt", T=-16, H=-18, uaf=170, faf=110, sw=60, grip=0, uab=150, fab=70,
     thf=150, shf=184, thb=208, shb=196)
pose("vk_kneel", T=20, H=10, uaf=160, faf=140, sw=150, grip=0, uab=140, fab=60,
     thf=95, shf=185, thb=150, shb=265)
pose("vk_blind", "vk_guard", T=4, H=-6, uab=120, fab=40)
pose("vk_slam", T=48, H=34, uaf=105, faf=135, sw=142, grip=0, uab=170, fab=130,
     thf=108, shf=176, thb=246, shb=246)


def build(drawn=True, look=False):
    T = {"A": Track(facing=1), "B": Track(facing=-1)}
    ev = []

    def E(t, kind, **kw):
        ev.append((t, kind, kw))

    if look:
        T["A"].key(0, "nj_guard", -200)
        T["B"].key(0, "vk_guard", 110)
        T["A"].key(1.0, "nj_guard", -198)
        T["B"].key(1.0, "vk_guard", 112)
        # second still: wall-run up the palisade, the axe coming round
        T["A"].face(1.5, -1)
        T["A"].key(1.6, "run1", -330, T=30)
        T["A"].key(2.0, "nj_wallrun", -360, rot=-75, air=90)
        T["A"].key(2.6, "nj_wallrun", -360, rot=-75, air=90)
        T["B"].key(1.6, "vk_guard", 0)
        T["B"].key(2.0, "vk_over_wind", -150)
        T["B"].key(2.6, "vk_over_wind", -150)
        E(0.0, "frame", ids=["A", "B", WALL])
        return dict(fighters=[("B", T["B"], VIKING), ("A", T["A"], NINJA)], events=ev, end=2.6,
                    title=(("NINJA", "#232a40"), ("VIKING", "#a8242c")),
                    springy=True, fluid=True, drawn=drawn, theme="fjord",
                    scene=dict(wall=WALL, wall_h=250))

    X = {"A": 0.0, "B": 0.0}
    NX = {}                      # extra keys on every ninja key (hidden, nosw)

    def A(t, name, x=None, e="io", **kw):
        if x is None:
            x = X["A"]
        X["A"] = x
        T["A"].key(t, name, x, e, **dict(NX, **kw))

    def B(t, name, x=None, e="io", **kw):
        if x is None:
            x = X["B"]
        X["B"] = x
        T["B"].key(t, name, x, e, **kw)

    def stop(t, d):
        E(t, "hitstop", dur=d)

    TOP = 250                    # palisade top
    # =========================================================== 0-4.3 intro
    # the viking strides in toward the palisade; smoke on the wall top: the
    # ninja is crouched up there. He leaps over the viking's head.
    T["B"].face(0, -1)
    bx = 400
    B(0.0, "vk_rwalk1", bx)
    for i in range(7):
        tt = 0.30 * (i + 1)
        bx -= 60
        B(tt, "vk_rwalk2" if i % 2 == 0 else "vk_rwalk1", bx)
        E(tt, "step", who="B", v=0.9)
        E(tt, "stomp", x=bx, v=0.25)
    bx -= 18                                            # 138
    B(2.35, "vk_rest", bx, "out")
    T["A"].face(0, 1)
    A(0.0, "nj_perch", -500, air=TOP, hidden=1)
    A(0.95, "nj_perch", -500, air=TOP, hidden=1)
    E(1.0, "smoke", x=-500, y=TOP + 40, r=70, dur=1.3, n=12, v=0.6)
    A(1.02, "nj_perch", -500, air=TOP, hidden=0)
    A(1.9, "nj_perch", -498, air=TOP)
    # the viking stops, bites the rim of his shield and roars
    B(2.55, "vk_bite", bx, "io")
    B(2.85, "vk_bite", bx, "io", H=-8)
    B(3.05, "vk_roar", bx + 6, "snap")
    E(3.05, "roar", v=1.0)
    E(3.05, "radial", pt=(bx, 150))
    # leap from the wall top over his head
    A(2.95, "nj_perch", -496, "back", air=TOP - 6, sq=-0.14)
    A(3.10, "jump_tuck", -380, "out", air=TOP + 40, rot=0, sheath=1, sw=150, grip=0)
    E(3.08, "swoosh", v=0.8)
    A(3.40, "jump_tuck", -40, "io", air=300, rot=360, sheath=1, sw=150, grip=0)
    A(3.70, "nj_perch", 320, "in", air=0, rot=360, sq=-0.12)
    E(3.70, "ground", x=320, v=0.6)
    B(3.40, "vk_roar", bx + 2, "io", H=10, uaf=120, faf=110, sw=120)          # looks up as he passes
    T["B"].face(3.55, 1)
    B(3.75, "vk_guard", bx - 20, "out")
    T["A"].face(3.75, -1)
    A(3.88, "nj_reach_back", 305, "io", rot=360)
    A(4.04, "nj_draw", 302, "snap", rot=360)
    E(4.0, "draw", v=0.9)
    A(4.30, "nj_guard", 300, "out", rot=360)
    RN = dict(rot=360)
    E(4.25, "banner", text="FIGHT!")
    E(4.25, "fight")
    E(0.0, "frame", ids=["B"])
    E(0.9, "frame", ids=["A", "B"])
    ax = 300
    bx = X["B"]

    # =========================================================== 4.5-9.5 kunai
    # three kunai thrown with the free hand: two thunk into the shield, the
    # third sticks in his arm. He pulls it out and laughs.
    k_ts = (4.65, 5.05, 5.40)
    for i, kt in enumerate(k_ts):
        A(kt - 0.16, "nj_throw_wind", ax + 4, "back", **RN)
        A(kt, "nj_throw", ax - 14, "snap", **RN)
        A(kt + 0.2, "nj_guard", ax - 6, "out", **RN)
        ax -= 6
    B(4.55, "vk_shield_up", bx, "snap")
    E(k_ts[0], "kunai", who="A", on="B", tf=k_ts[0] + 0.16, at="shield", off=(0.25, 0.35), until=7.3)
    E(k_ts[1], "kunai", who="A", on="B", tf=k_ts[1] + 0.16, at="shield", off=(-0.2, -0.25), until=7.3)
    B(k_ts[1] + 0.18, "vk_shield_up", bx - 6, "out", T=-4)
    B(k_ts[2] - 0.02, "vk_guard", bx - 4, "io")
    E(k_ts[2], "kunai", who="A", on="B", tf=k_ts[2] + 0.15, at="arm", u=0.45, until=6.55, toss=(60, 220))
    E(k_ts[2] + 0.15, "flinch", who="B", v=0.7)
    B(k_ts[2] + 0.17, "vk_hurt", bx - 2, "snap")
    B(5.95, "vk_rip", bx, "io")
    B(6.35, "vk_rip", bx, "io", H=18)
    B(6.55, "vk_rip_out", bx, "snap")
    E(6.55, "zip", v=0.5)
    B(6.95, "vk_laugh", bx, "io")
    E(6.95, "laugh", v=1.0)
    B(7.25, "vk_laugh", bx, "io", H=-24)
    # the two kunai in the shield are knocked off when he slams it on the ground
    B(7.30, "vk_guard", bx, "snap", sq=-0.06)
    E(7.30, "shieldbang", by="B", on="A", v=0.7, nosolve=True)
    A(5.9, "nj_guard", ax, "io", **RN)
    A(6.9, "nj_guard", ax + 4, "io", **RN)
    # he charges with the shield; the ninja vaults clean over him
    ch = 7.55
    for i in range(4):
        tt = ch + 0.18 * (i + 1)
        bx += 52
        B(tt, "vk_charge2" if i % 2 == 0 else "vk_charge1", bx)
        E(tt, "step", who="B", v=0.9)
    E(ch + 0.1, "roar", v=0.6)
    tb = ch + 0.18 * 4                                   # 8.27, bx = 326
    A(tb - 0.30, "crouch", ax, "back", sq=-0.16, sw=60, grip=1, **RN)
    A(tb - 0.12, "jump_tuck", ax - 40, "out", air=120, rot=360, sw=-110, grip=1)
    E(tb - 0.13, "swoosh", v=0.9)
    A(tb + 0.10, "jump_tuck", ax - 200, "io", air=150, rot=720, sw=-110, grip=1)
    A(tb + 0.34, "crouch", ax - 380, "in", rot=720, sq=-0.14)
    E(tb + 0.34, "ground", x=ax - 380, v=0.7)
    T["A"].face(tb + 0.38, 1)
    RN = dict(rot=720)
    ax -= 380                                            # -164
    B(tb + 0.05, "vk_bash", bx + 40, "snap")
    E(tb + 0.05, "zip", v=0.7)
    B(tb + 0.32, "vk_bash", bx + 70, "out", T=10)
    E(tb + 0.32, "skid", x=bx + 70, v=0.8)
    bx += 70                                             # 396
    T["B"].face(tb + 0.55, -1)
    B(tb + 0.75, "vk_guard", bx - 20, "io")
    bx -= 20
    A(tb + 0.70, "nj_guard", ax + 10, "io", **RN)
    ax += 10

    # =========================================================== 9-17 blade vs axe
    # spacing (absolute x): neutral hips ~280 apart; the axe strikes from
    # ~240, the ninjato only lands from ~160.
    g0 = tb + 0.95
    A(g0, "walk1", -110, **RN)
    E(g0, "step", who="A", v=0.5)
    B(g0 + 0.05, "vk_walk1", 230)
    E(g0 + 0.05, "step", who="B", v=0.8)
    A(g0 + 0.25, "walk2", -90, **RN)
    E(g0 + 0.25, "step", who="A", v=0.5)
    B(g0 + 0.32, "vk_walk2", 195)
    E(g0 + 0.32, "step", who="B", v=0.8)
    A(g0 + 0.45, "nj_guard", -90, "io", **RN)
    # c1: the axe comes over the top first; he slips back and it bites the snow
    c1 = g0 + 0.80
    B(c1 - 0.24, "vk_over_wind", 200, "back")
    B(c1, "vk_slam", 150, "snap")
    E(c1 - 0.05, "swoosh", v=1.0, heavy=True)
    A(c1 - 0.14, "nj_dodge", -135, "snap", **RN)
    E(c1, "slam", by="B", v=0.8)
    stop(c1, 0.06)
    A(c1 + 0.2, "nj_dodge", -140, "out", **RN)
    B(c1 + 0.28, "vk_slam", 152, "out", T=50)
    # c2: in over the low axe: side cut, the shield comes round to take it
    c2 = c1 + 0.55
    A(c2 - 0.18, "side_wind", -145, "back", **RN)
    A(c2, "side_cut", -20, "snap", **RN)
    E(c2 - 0.04, "swoosh", v=0.9)
    B(c2 - 0.14, "vk_guard", 154, "io")
    B(c2 - 0.02, "vk_shield_up", 156, "snap")
    E(c2, "shieldhit", by="A", on="B", v=1.0)
    stop(c2, 0.05)
    B(c2 + 0.10, "vk_shield_up", 170, "out", T=-8)
    A(c2 + 0.2, "side_cut", -26, "out", **RN)
    # c3: rising cut, met on the axe haft
    c3 = c2 + 0.45
    A(c3 - 0.16, "rise_wind", -30, "back", **RN)
    A(c3, "rise_cut", -8, "snap", **RN)
    E(c3 - 0.04, "swoosh", v=0.9)
    B(c3 - 0.10, "vk_guard", 170, "io")
    B(c3 - 0.01, "vk_guard", 166, "snap", uaf=110, faf=20, sw=-10)
    E(c3, "clash", v=1.0)
    stop(c3, 0.06)
    A(c3 + 0.18, "nj_guard", -15, "out", **RN)
    B(c3 + 0.2, "vk_guard", 172, "out")
    # c4: the viking answers with a flat swing; he blocks, sliding back
    c4 = c3 + 0.55
    B(c4 - 0.22, "vk_side_wind", 180, "back")
    B(c4, "vk_side", 140, "snap")
    E(c4 - 0.05, "swoosh", v=1.0, heavy=True)
    A(c4 - 0.10, "block_mid", -18, "io", **RN)
    A(c4 - 0.01, "block_mid", -22, "snap", **RN)
    E(c4, "clash", v=1.3, big=True)
    stop(c4, 0.08)
    A(c4 + 0.18, "block_mid", -75, "out", T=-14, **RN)
    E(c4 + 0.12, "skid", x=-75, v=0.6)
    B(c4 + 0.24, "vk_side", 136, "out", T=16)
    B(c4 + 0.5, "vk_guard", 150, "io")
    A(c4 + 0.45, "nj_guard", -70, "io", **RN)
    # c5, c6: two fast cuts high and low, both on the shield
    for i, (w_, s_, hi) in enumerate((("high_wind", "high_cut", True), ("side_wind", "side_cut", False))):
        cc = c4 + 0.85 + i * 0.42
        x0 = -70 + 25 * i
        A(cc - 0.16, w_, x0 - 6, "back", **RN)
        A(cc, s_, x0 + 70, "snap", **RN)
        E(cc - 0.04, "swoosh", v=0.9)
        B(cc - 0.10, "vk_guard", 150 + 6 * i, "io")
        B(cc - 0.02, "vk_shield_up" if hi else "vk_guard", 150 + 6 * i, "snap",
          **({} if hi else dict(uab=150, fab=110, T=18)))
        E(cc, "shieldhit", by="A", on="B", v=0.9 + 0.2 * i)
        stop(cc, 0.05)
        A(cc + 0.16, "nj_guard", x0 + 25, "out", **RN)
        B(cc + 0.12, "vk_guard", 156 + 6 * i, "out")
    # c7: the beard of the axe hooks the ninjato and yanks it out wide
    # e1: backhand rising swing, caught high on the ninjato
    e1 = c4 + 0.85 + 2 * 0.42 + 0.25
    B(e1 - 0.20, "vk_hook_wind", 168, "back")
    B(e1, "vk_rise", 150, "snap", sw=110, uaf=70, faf=80)
    E(e1 - 0.05, "swoosh", v=1.0, heavy=True)
    A(e1 - 0.10, "nj_guard", -22, "io", **RN)
    A(e1 - 0.01, "block_high", -26, "snap", **RN)
    E(e1, "clash", v=1.2)
    stop(e1, 0.06)
    A(e1 + 0.16, "block_high", -55, "out", T=-10, **RN)
    B(e1 + 0.2, "vk_rise", 154, "out", T=-12)
    # e2: low cut at the shins, the shield rim drops to take it
    e2 = e1 + 0.48
    A(e2 - 0.16, "crouch", -60, "back", **RN)
    A(e2, "h_low_cut", 0, "snap", **RN)
    E(e2 - 0.04, "swoosh", v=0.9)
    B(e2 - 0.12, "vk_guard", 156, "io")
    B(e2 - 0.02, "vk_guard", 154, "snap", uab=160, fab=130, T=24, H=14)
    E(e2, "shieldhit", by="A", on="B", v=1.0)
    stop(e2, 0.05)
    A(e2 + 0.18, "nj_guard", -15, "out", **RN)
    # e3: he shoves the shield into him; the ninja hops back out of it
    e3 = e2 + 0.48
    B(e3 - 0.16, "vk_bash_wind", 160, "back", sq=-0.08)
    B(e3, "vk_bash", 105, "snap")
    E(e3 - 0.03, "zip", v=0.8)
    A(e3 - 0.12, "crouch", -20, "back", sq=-0.12, **RN)
    A(e3 + 0.06, "jump_tuck", -130, "out", air=45, sw=60, grip=1, **RN)
    E(e3 + 0.04, "swoosh", v=0.7)
    A(e3 + 0.28, "crouch", -155, "in", sq=-0.12, **RN)
    E(e3 + 0.28, "ground", x=-155, v=0.5)
    B(e3 + 0.3, "vk_bash", 110, "out", T=12)
    B(e3 + 0.6, "vk_guard", 165, "io")
    A(e3 + 0.6, "nj_guard", -60, "io", **RN)
    c7 = e3 + 0.95
    A(c7 - 0.16, "rise_wind", -50, "back", **RN)
    A(c7, "rise_cut", -25, "snap", **RN)
    E(c7 - 0.04, "swoosh", v=0.9)
    B(c7 - 0.20, "vk_over_wind", 205, "back")
    B(c7, "vk_hook", 195, "snap", sw=80)
    E(c7, "clash", v=1.2, big=True)
    stop(c7, 0.08)
    E(c7 + 0.05, "ooh", v=0.6)
    y7 = c7 + 0.22
    B(y7, "vk_yank", 185, "snap")
    E(y7, "zip", v=0.8)
    A(y7, "stagger", 55, "snap", uaf=60, faf=40, sw=60, grip=0, T=30, **RN)
    # c8: front kick to the chest: he is launched back into the palisade
    c8 = y7 + 0.30
    B(c8 - 0.18, "vk_kick_wind", 180, "back")
    B(c8, "vk_kick", 150, "snap")
    E(c8, "hit", by="B", on="A", part="ftf", v=1.4, big=True, dmg=0)
    stop(c8, 0.09)
    E(c8 + 0.04, "ooh", v=0.9)
    A(c8 + 0.02, "recoil", 45, "snap", **RN)
    A(c8 + 0.22, "tumble", -200, "out", air=50, rot=720 - 200, sw=120, grip=0)
    wallx = WALL + 18
    tw = c8 + 0.46
    A(tw, "nj_slump", wallx + 4, "in", air=40, rot=720, sw=120, grip=0)
    E(tw, "hit", by="B", on="A", part="hilt0", contact=(WALL + 2, 80), v=1.2, dmg=0, nosolve=True)
    E(tw, "wallhit", by="B", y=90, v=0.6)
    stop(tw, 0.07)
    A(tw + 0.35, "nj_slump", wallx + 8, "in", air=0, rot=720, sw=120, grip=0)
    E(tw + 0.35, "thud", v=0.8)
    E(tw + 0.35, "dust", x=wallx + 8, v=0.6)
    B(c8 + 0.30, "vk_kick", 154, "out")
    B(c8 + 0.60, "vk_guard", 150, "io")
    bx = 150
    ax = wallx + 8
    # =========================================================== 17-21 wall run
    # he gets up as the viking stalks in for an overhead; runs up the wall,
    # the axe bites the logs under his feet, he kicks off and flips over him
    # with a cut across the shoulder
    gu = tw + 0.95
    A(gu, "crouch", ax + 20, "out", sq=-0.1, **RN)
    A(gu + 0.3, "nj_guard", ax + 40, "io", **RN)
    ax += 40
    for i in range(4):
        tt = gu - 0.45 + 0.3 * (i + 1)
        bx -= 85
        B(tt, "vk_walk2" if i % 2 == 0 else "vk_walk1", bx)
        E(tt, "step", who="B", v=0.9)
    wr = gu + 1.05                                        # wall run starts
    B(wr - 0.05, "vk_over_wind", bx - 10, "back")
    T["A"].face(wr - 0.12, -1)
    A(wr - 0.04, "run1", ax - 25, "snap", **RN)
    E(wr - 0.04, "step", who="A", v=0.6)
    A(wr + 0.10, "nj_wallrun", WALL + 26, "io", rot=720 - 75, air=30)
    E(wr + 0.10, "step", who="A", v=0.6)
    A(wr + 0.24, "nj_wallrun", WALL + 26, "io", rot=720 - 75, air=95, thf=160, shf=210, thb=200, shb=170)
    E(wr + 0.24, "step", who="A", v=0.6)
    A(wr + 0.38, "nj_wallrun", WALL + 28, "io", rot=720 - 75, air=150)
    E(wr + 0.38, "step", who="A", v=0.6)
    bite = wr + 0.30
    B(bite, "vk_stuck", WALL + 168, "snap", sw=112)
    E(bite - 0.05, "swoosh", v=1.0, heavy=True)
    E(bite, "wallhit", by="B", v=1.2)
    stop(bite, 0.07)
    bx = WALL + 168
    # kick off backwards, flip over him; the cut lands on the way over
    ko = wr + 0.46
    A(ko, "jump_tuck", WALL + 60, "snap", rot=720 - 150, air=180, sw=-110, grip=1)
    E(ko, "swoosh", v=0.9)
    T["A"].face(ko + 0.06, 1)
    cut = ko + 0.20
    A(cut - 0.07, "nj_air_slash_wind", bx - 30, "io", rot=720 - 330, air=170)
    A(cut, "nj_flip_cut", bx - 5, "snap", rot=720 - 360, air=120, sw=172)
    E(cut, "hit", by="A", on="B", v=1.2, dmg=0, big=True)
    stop(cut, 0.08)
    E(cut + 0.04, "ooh", v=1.0)
    B(cut + 0.02, "vk_stuck", bx + 4, "snap", T=30, H=10)
    A(cut + 0.30, "crouch", bx + 240, "in", rot=720 - 360, air=0, sq=-0.14)
    E(cut + 0.30, "ground", x=bx + 240, v=0.7)
    RN = dict(rot=360)
    T["A"].face(cut + 0.32, -1)
    ax = bx + 240
    A(cut + 0.6, "nj_guard", ax + 10, "io", **RN)
    ax += 10
    # he wrenches the axe out of the logs and turns
    B(cut + 0.45, "vk_wrench", bx + 10, "back")
    B(cut + 0.75, "vk_wrench", bx + 30, "snap", sw=60)
    E(cut + 0.75, "wallchop", v=0.5)
    T["B"].face(cut + 0.9, 1)
    B(cut + 1.05, "vk_guard", bx + 40, "io")
    bx += 40

    # =========================================================== 21-27 berserk
    rg = cut + 1.35
    B(rg, "vk_roar", bx, "snap")
    E(rg, "rage", who="B")
    E(rg, "roar", v=1.3)
    E(rg, "radial", pt=(bx, 150))
    B(rg + 0.6, "vk_roar", bx - 4, "io", H=-36)
    B(rg + 0.85, "vk_guard", bx + 6, "io")
    A(rg + 0.5, "nj_guard", ax - 6, "io", **RN)
    ax -= 6
    # three overhead chops, faster each time, cracking the frozen ground
    # he answers the roar with three fast cuts: the viking just walks
    # through them behind the shield
    for i, (w_, s_, hi) in enumerate((("high_wind", "high_cut", True), ("side_wind", "side_cut", False),
                                      ("rise_wind", "rise_cut", True))):
        cc = rg + 1.0 + i * 0.4
        bx += 20
        A(cc - 0.15, w_, bx + 230, "back", **RN)
        A(cc, s_, bx + 165, "snap", **RN)
        E(cc - 0.04, "swoosh", v=0.9)
        B(cc - 0.12, "vk_walk1" if i % 2 == 0 else "vk_walk2", bx - 4, "io")
        E(cc - 0.12, "step", who="B", v=0.9)
        B(cc - 0.02, "vk_shield_up" if hi else "vk_guard", bx, "snap",
          **({} if hi else dict(uab=150, fab=110, T=18)))
        E(cc, "shieldhit", by="A", on="B", v=1.0 + 0.1 * i)
        stop(cc, 0.05)
        A(cc + 0.15, "nj_guard", bx + 215, "out", **RN)
    ax = bx + 225
    A(rg + 2.2, "nj_guard", ax, "io", **RN)
    B(rg + 2.15, "vk_guard", bx, "io")
    rg += 1.6
    # berserk flurry: two wild flat swings he ducks and sways under, the
    # third he has to take on the blade
    fl = rg + 1.0
    for i in range(3):
        cc = fl + i * 0.55
        bx += 45 + (15 if i == 2 else 0)
        B(cc - 0.24, "vk_side_wind", bx - 10, "back")
        E(cc - 0.24, "step", who="B", v=0.9)
        B(cc, "vk_side", bx + 20, "snap")
        E(cc - 0.05, "swoosh", v=1.1, heavy=True)
        if i == 0:
            A(cc - 0.2, "nj_dodge", ax + 70, "out", uaf=215, faf=235, sw=250, **RN)
            A(cc + 0.2, "nj_guard", ax + 60, "out", **RN)
            ax += 60
        elif i == 1:
            A(cc - 0.2, "nj_dodge", ax + 90, "out", uaf=215, faf=235, sw=250, **RN)
            A(cc + 0.2, "nj_guard", ax + 80, "out", **RN)
            ax += 80
        else:
            A(cc - 0.10, "block_mid", ax + 12, "io", **RN)
            A(cc - 0.01, "block_mid", ax + 28, "snap", **RN)
            E(cc, "clash", v=1.4, big=True)
            stop(cc, 0.08)
            A(cc + 0.2, "block_mid", ax + 65, "out", T=-14, **RN)
            E(cc + 0.14, "skid", x=ax + 65, v=0.6)
            A(cc + 0.5, "nj_guard", ax + 60, "io", **RN)
            ax += 60
        B(cc + 0.26, "vk_side", bx + 26, "out", T=16)
    B(fl + 1.1 + 0.55, "vk_guard", bx + 20, "io")
    bx += 20
    rg += 2.4
    bx_ = bx
    for i, (dt_, step_) in enumerate(((1.2, 70), (0.62, 70), (0.56, 65))):
        cc = rg + 0.85 + sum(d for d, _ in ((1.2, 0), (0.62, 0), (0.56, 0))[:i + 1]) - 0.0
        B(cc - 0.22, "vk_over_wind", bx_ + 10, "back")
        bx_ += step_
        E(cc - 0.05, "swoosh", v=1.1, heavy=True)
        if i < 2:
            B(cc, "vk_slam", bx_, "snap")
            A(cc - 0.18, "nj_dodge", ax + 80, "snap", **RN)
            A(cc + 0.12, "nj_guard", ax + 90, "out", **RN)
            ax += 90
            E(cc, "slam", by="B", v=1.0 + 0.2 * i)
            stop(cc, 0.06)
            B(cc + 0.26, "vk_slam", bx_ + 4, "out", T=48)
        else:
            # the third is caught on the ninjato: steel rings, the sword flies
            B(cc, "vk_over", bx_, "snap", sw=140)
            A(cc - 0.10, "block_high", ax + 6, "io", **RN)
            A(cc - 0.01, "block_high", ax + 4, "snap", **RN)
            E(cc, "clash", v=1.5, big=True)
            stop(cc, 0.09)
            E(cc + 0.01, "loose", id=1, lk="fling", who="A", tl=cc + 0.75, xl=ax + 230, land_ang=170, spin=2,
              tp=None)
            NX["nosw"] = 1
            A(cc + 0.03, "recoil", ax + 30, "snap", **RN)
            A(cc + 0.3, "stagger", ax + 80, "out", **RN)
            B(cc + 0.25, "vk_over", bx_ + 4, "out", T=20)
            dis = cc
    ax += 80
    bx = bx_ + 4
    # shield bash into the open chest: he rolls away through the snow
    sb = dis + 0.55
    B(sb - 0.18, "vk_bash_wind", bx, "back", sq=-0.08)
    B(sb, "vk_bash", ax - 140, "snap")
    E(sb - 0.03, "zip", v=0.8)
    E(sb, "hit", by="B", on="A", part="hab", v=1.3, dmg=0, big=True, nosolve=True)
    stop(sb, 0.08)
    A(sb + 0.02, "recoil", ax + 20, "snap", **RN)
    A(sb + 0.25, "tumble", ax + 120, "out", air=40, rot=360 - 200)
    A(sb + 0.55, "tumble", ax + 200, "io", air=0, rot=0)
    E(sb + 0.55, "thud", v=0.9)
    E(sb + 0.55, "skid", x=ax + 200, v=0.8)
    RN = dict(rot=0)
    A(sb + 0.9, "nj_kneel", ax + 220, "out", **RN)
    B(sb + 0.3, "vk_bash", ax - 134, "out", T=14)
    B(sb + 0.65, "vk_guard", ax - 130, "io")
    ax += 220
    bx = ax - 350

    # =========================================================== 27-33 smoke
    # the viking walks in for the kill; the smoke bomb bursts at the ninja's feet
    for i in range(3):
        tt = sb + 0.95 + 0.32 * i
        bx += 40
        B(tt, "vk_walk1" if i % 2 == 0 else "vk_walk2", bx)
        E(tt, "step", who="B", v=1.0)
    sm = sb + 1.95                                       # bx = ax - 230
    A(sm - 0.2, "nj_bomb", ax, "back", **RN)
    A(sm, "nj_kneel", ax, "snap", **RN)
    NX["hidden"] = 1
    A(sm + 0.12, "nj_kneel", ax, "io", **RN)
    B(sm + 0.05, "vk_hurt", bx - 10, "snap", H=-30)       # flinches at the flash
    # he swings blind into the edge of the cloud
    bl1 = sm + 0.75
    B(bl1 - 0.25, "vk_side_wind", bx, "back")
    B(bl1, "vk_side", bx + 30, "snap")
    E(bl1 - 0.05, "swoosh", v=1.1, heavy=True)
    B(bl1 + 0.3, "vk_side", bx + 34, "out", T=10)
    bl2 = bl1 + 0.75
    B(bl2 - 0.25, "vk_over_wind", bx + 30, "back")
    B(bl2, "vk_slam", bx + 55, "snap")
    E(bl2 - 0.05, "swoosh", v=1.1, heavy=True)
    E(bl2, "slam", by="B", v=0.8)
    stop(bl2, 0.05)
    bx += 55                                             # ax - 175
    B(bl2 + 0.35, "vk_blind", bx - 10, "out")
    bx -= 10
    # the ninja takes his sword back from the snow, unseen
    for _t, _k, _kw in ev:
        if _k == "loose" and _kw.get("id") == 1:
            _kw["tp"] = bl2
    NX["nosw"] = 0
    A(bl2 + 0.1, "nj_guard", ax, "io", **RN)
    # kunai out of the smoke from three sides
    kx = bl2 + 0.55
    B(kx - 0.1, "vk_blind", bx, "io", H=10)
    E(kx, "kunai", src=(ax - 50, 110), on="B", tf=kx + 0.12, at="thigh", u=0.55, blood=8)
    E(kx + 0.12, "flinch", who="B", v=0.8)
    B(kx + 0.14, "vk_hurt", bx - 6, "snap")
    E(kx + 0.55, "kunai", src=(ax + 10, 240), on="B", tf=kx + 0.69, at="armb", u=0.4, blood=8)
    E(kx + 0.69, "flinch", who="B", v=0.8)
    B(kx + 0.71, "vk_hurt", bx - 10, "snap", H=-30)
    E(kx + 1.0, "kunai", src=(ax - 40, 40), on="B", tf=kx + 1.12, at="thigh", u=0.35, blood=10)
    E(kx + 1.12, "flinch", who="B", v=1.0)
    B(kx + 1.16, "vk_kneel", bx - 10, "snap")
    E(kx + 1.16, "ground", x=bx, v=0.7)
    E(kx + 1.2, "ooh", v=1.0)
    bx -= 10
    smoke_x = ax

    # =========================================================== 33-36 finish
    # he rises roaring and brings everything down on the middle of the cloud;
    # the smoke splits on empty snow. The ninja is behind him.
    fr = kx + 1.75
    B(fr, "vk_roar", bx, "out")
    E(fr, "roar", v=1.4)
    E(fr, "radial", pt=(bx, 150))
    fc = fr + 0.75
    E(sm, "smoke", x=smoke_x, y=45, r=125, dur=fc + 0.35 - sm, n=24, v=1.2, alpha=0.82)
    B(fc - 0.28, "vk_over_wind", bx + 10, "back", sq=0.06)
    B(fc, "vk_slam", bx + 90, "snap")
    E(fc - 0.06, "swoosh", v=1.3, heavy=True)
    E(fc, "slam", by="B", v=1.5, big=True)
    stop(fc, 0.07)
    bx += 90
    B(fc + 0.35, "vk_slam", bx + 4, "out", T=48)
    # he was never there: he waits behind the viking's back
    T["A"].face(fc - 0.4, 1)
    NX["hidden"] = 0
    A(fc + 0.05, "nj_guard", bx - 230, "io", hidden=0, rot=0)
    A(fc + 0.5, "nj_guard", bx - 228, "io")
    ax = bx - 228
    B(fc + 0.65, "vk_slam", bx + 2, "io", T=40, H=0)
    T["B"].face(fc + 0.85, -1)
    tk = fc + 1.05
    B(tk - 0.18, "vk_side_wind", bx - 6, "back")
    E(tk - 0.30, "slowmo", a0=tk - 0.30, a1=tk + 0.06, rate=0.3)
    A(tk - 0.16, "iai_deep", ax - 4, "back", sheath=0, sw=60, uaf=150, faf=100)
    A(tk - 0.04, "nj_dash_cut", bx - 150, "snap", air=30, uaf=200, faf=180, sw=-40)
    A(tk, "nj_dash_cut", bx - 95, "lin", air=34)
    A(tk + 0.10, "nj_dash_cut", bx + 120, "out", air=0, uaf=110, faf=110, sw=120)
    E(tk - 0.01, "iai", v=1.0)
    E(tk, "decap", by="A", who="B")
    E(tk + 0.01, "kill", song=True)
    E(tk + 0.10, "wow", v=1.0)
    stop(tk, 0.10)
    B(tk, "vk_side_wind", bx - 8, "io", headless=1)
    E(1.0, "song", name="song_after_dark", drop=30.85, drop_at=tk, duck_at=tk - 1.6,
      pre=0.30, duck=0.10, post=0.95)
    ax = bx + 120
    fz = tk + 0.12
    E(fz, "freezeframe", dur=1.2, zoom=0.18, x=bx + 40)
    A(fz + 0.25, "nj_after", ax + 8, "out")
    B(fz + 0.35, "vk_kneel", bx - 10, "out", headless=1)
    B(fz + 0.85, "fallen", bx - 60, "in", headless=1, nosw=1, noshield=0)
    E(fz + 0.4, "frame", ids=["A", bx - 170])
    E(fz + 0.85, "thud", v=1.0)
    E(fz + 0.85, "dust", x=bx - 60, v=1.0)
    A(fz + 1.0, "nj_after", ax + 8, "io", H=10)
    A(fz + 1.35, "sw_chiburi", ax + 8, "snap")
    E(fz + 1.35, "zip", v=0.5)
    A(fz + 1.75, "nj_sheathe", ax + 6, "io")
    A(fz + 2.05, "nj_idle", ax + 6, "snap")
    E(fz + 2.05, "sheathe", v=1.0)
    E(fz + 2.2, "winner", name="NINJA WINS", color="#232a40")
    end = fz + 5.0
    A(end, "nj_idle", ax + 6, "io", H=-4)
    B(end, "fallen", bx - 60, "io", headless=1, nosw=1)
    return dict(fighters=[("B", T["B"], VIKING), ("A", T["A"], NINJA)], events=ev, end=end,
                title=(("NINJA", "#232a40"), ("VIKING", "#a8242c")),
                springy=True, fluid=True, drawn=drawn, theme="fjord", red_hits=True,
                scene=dict(wall=WALL, wall_h=TOP), clear_hands=24)
