"""Fight 10: "GLADIATOR vs SPARTAN" in a Roman arena.

RETIARIUS (Roman net fighter): bare head, manica + galerus on the trident
arm, white subligaculum and balteus, leg bindings, trident and cast net,
pugio. SPARTAN (hoplite, Thermopylae era): Corinthian helmet with a crimson
crest, long hair, linothorax over a crimson tunic, bronze greaves, the aspis
with the Lambda, dory with a sauroter, xiphos. Gear notes: ancient.py.
"""
from rig import Track, pose
import choreo_ambush  # noqa: F401  (shared poses)

SKIN_G = "#b07443"      # gladiator: sun-tanned
SKIN_S = "#c99063"      # spartan

GLAD = dict(name="GLADIATOR", kit="retiarius", body=SKIN_G, back="#8a5530", outline="#20140c",
            hair="#24160c", sword="spear", spear_kind="trident", blade=104, butt=58,
            grip_off=-30, head_len=24, wood="#7b5634", steel="#dfe5ea",
            alt_kind="pugio", alt_blade=24, ghost="#c58a5a", trail="#fff1e0", limb=8.5,
            size=1.0, springs={"sw": (60, 0.62)})
SPARTAN = dict(name="SPARTAN", kit="hoplite", body=SKIN_S, back="#a06e48", outline="#20140c",
               hair="#2a1a10", locks="#2a1a10", crest="#a3161d", shield="aspis",
               sword="spear", spear_kind="dory", blade=146, butt=84, head_len=28,
               wood="#a77a48", steel="#d9dde0", alt_kind="xiphos", alt_blade=50,
               ghost="#d9a060", trail="#fff0d6", limb=8.5, size=1.04, cloak=True,
               springs={"sw": (60, 0.62)})

# ---------------------------------------------------------------- retiarius
# trident two-handed would need the net hand: he holds the trident in the
# front (left) hand, the net bundle hangs from the back (right) hand
pose("rt_guard", T=10, H=4, uaf=120, faf=80, sw=102, grip=0, uab=200, fab=160,
     thf=140, shf=182, thb=220, shb=200)
pose("rt_rest", T=2, H=0, uaf=160, faf=120, sw=4, grip=0, uab=190, fab=176,
     thf=165, shf=180, thb=195, shb=184)
pose("rt_low", "rt_guard", T=18, uaf=140, faf=95, sw=96, thf=128, thb=230, shb=212)
pose("rt_walk1", "rt_guard", thf=160, shf=186, thb=200, shb=212)
pose("rt_walk2", "rt_guard", thf=200, shf=188, thb=162, shb=176)
pose("rt_jab_wind", "rt_guard", T=-4, uaf=200, faf=140, sw=84, thf=150, thb=212)
pose("rt_jab", T=30, H=18, uaf=95, faf=88, sw=88, grip=0, uab=230, fab=200,
     thf=110, shf=176, thb=240, shb=236)
pose("rt_spin", "rt_guard", uab=60, fab=10)          # net swung overhead
pose("rt_cast_wind", T=-14, H=-6, uaf=150, faf=100, sw=70, grip=0, uab=230, fab=260,
     thf=150, shf=182, thb=212, shb=196)
pose("rt_cast", T=26, H=14, uaf=150, faf=110, sw=96, grip=0, uab=80, fab=70,
     thf=118, shf=176, thb=236, shb=226)
pose("rt_two", T=12, H=6, uaf=135, faf=80, sw=78, grip=1, uab=190, fab=170,
     thf=140, shf=182, thb=220, shb=200)
pose("rt_stab_down", T=40, H=30, uaf=100, faf=130, sw=128, grip=1,
     thf=112, shf=178, thb=240, shb=232)
pose("rt_pugio", T=10, H=4, uaf=120, faf=60, sw=70, grip=0, uab=180, fab=120,
     thf=140, shf=182, thb=220, shb=200, alt=1)

# ---------------------------------------------------------------- hoplite
# aspis on the back (left) forearm across the chest, dory overhand
pose("hp_guard", T=8, H=2, uaf=70, faf=10, sw=70, grip=0, uab=120, fab=40,
     thf=145, shf=182, thb=215, shb=198)
pose("hp_rest", T=2, H=0, uaf=160, faf=120, sw=2, grip=0, uab=178, fab=172,
     thf=165, shf=180, thb=195, shb=184)
pose("hp_walk1", "hp_guard", thf=160, shf=186, thb=200, shb=212)
pose("hp_walk2", "hp_guard", thf=200, shf=188, thb=162, shb=176)
pose("hp_thrust_wind", "hp_guard", T=-6, uaf=10, faf=-20, sw=98)
pose("hp_thrust", T=26, H=14, uaf=40, faf=86, sw=96, grip=0, uab=110, fab=30,
     thf=112, shf=176, thb=240, shb=232)
pose("hp_bash", T=24, H=10, uaf=-40, faf=60, sw=110, grip=0, uab=95, fab=80,
     thf=115, shf=176, thb=238, shb=230)
pose("hp_xiphos", T=12, H=4, uaf=110, faf=60, sw=70, grip=0, uab=120, fab=40,
     thf=140, shf=182, thb=220, shb=200, alt=1)


# more retiarius poses
pose("rt_duck", T=34, H=62, uaf=95, faf=55, sw=78, grip=0, uab=200, fab=170,
     thf=112, shf=185, thb=232, shb=228, sq=-0.08)
pose("rt_over_wind", T=-10, H=-6, uaf=10, faf=-25, sw=-50, grip=0, uab=210, fab=190,
     thf=150, shf=182, thb=212, shb=196, sq=0.05)
pose("rt_over", T=26, H=16, uaf=110, faf=118, sw=128, grip=0, uab=220, fab=200,
     thf=118, shf=176, thb=238, shb=226, sq=-0.04)
pose("rt_reel", T=-8, H=-2, uaf=135, faf=90, sw=70, grip=0, uab=245, fab=250,
     thf=150, shf=182, thb=212, shb=196)
pose("rt_yank", T=-26, H=-14, uaf=120, faf=80, sw=60, grip=0, uab=255, fab=275,
     thf=118, shf=168, thb=230, shb=206, sq=0.04)
pose("rt_stab_wind", T=-8, H=-4, uaf=200, faf=120, sw=100, grip=1, uab=200, fab=180,
     thf=140, shf=182, thb=220, shb=200, sq=0.06)
pose("rt_stab", T=30, H=20, uaf=95, faf=100, sw=110, grip=1,
     thf=112, shf=176, thb=240, shb=232, sq=-0.06)
pose("rt_tug", T=-18, H=-10, uaf=105, faf=95, sw=108, grip=1,
     thf=120, shf=170, thb=228, shb=204)
pose("rt_lost", T=30, H=24, uaf=95, faf=90, sw=150, grip=0, uab=110, fab=100,
     thf=112, shf=176, thb=240, shb=232, nosw=1)
pose("rt_p_guard", T=14, H=6, uaf=130, faf=60, sw=72, grip=0, uab=160, fab=100,
     thf=138, shf=182, thb=222, shb=202, alt=1, nosw=0)
pose("rt_p_wind", "rt_p_guard", T=-8, uaf=230, faf=200, sw=-60)
pose("rt_p_slash", "rt_p_guard", T=30, H=16, uaf=92, faf=86, sw=88,
     thf=112, shf=176, thb=240, shb=232)
pose("rt_p_parry", "rt_p_guard", T=-4, uaf=110, faf=20, sw=28)
pose("rt_p_low", "rt_p_guard", T=52, H=36, uaf=110, faf=96, sw=96,
     thf=98, shf=190, thb=250, shb=262, sq=-0.12)
pose("rt_grab", T=70, H=50, uaf=150, faf=165, sw=120, grip=0, uab=160, fab=170,
     thf=100, shf=190, thb=240, shb=262, alt=0, nosw=1)
pose("rt_leap", T=4, H=-6, uaf=15, faf=-5, sw=150, grip=1, uab=200, fab=180,
     thf=100, shf=210, thb=140, shb=230, alt=0, nosw=0)
pose("rt_leap_stab", T=30, H=20, uaf=100, faf=135, sw=150, grip=1,
     thf=120, shf=190, thb=200, shb=230)

# more hoplite poses
pose("hp_shield_low", "hp_guard", T=22, H=16, uab=150, fab=120, thf=125, shf=180, thb=232, shb=214)
pose("hp_shield_high", "hp_guard", T=-4, H=-8, uab=60, fab=0)
pose("hp_thrust_low", "hp_thrust", T=34, H=22, uaf=110, faf=118, sw=118)
pose("hp_parry", "hp_guard", T=-6, H=-6, uaf=60, faf=0, sw=30)
pose("hp_unclasp", "hp_rest", uaf=20, faf=-140, sw=2, T=4)
pose("hp_fling", "hp_rest", T=-10, H=-8, uaf=-110, faf=-150, sw=2)
pose("hp_netted", T=34, H=55, uaf=40, faf=-40, sw=40, grip=0, uab=100, fab=40,
     thf=140, shf=182, thb=220, shb=200)
pose("hp_kneel", T=36, H=34, uaf=150, faf=120, sw=150, grip=0, uab=80, fab=20,
     thf=95, shf=185, thb=150, shb=265, nosw=1)
pose("hp_kneel_cover", "hp_kneel", T=22, H=24, uab=95, fab=55)
pose("hp_twist", "hp_kneel", T=-4, H=-8, uab=200, fab=230)
pose("hp_x_draw", "hp_kneel", uaf=200, faf=230, sw=-60, nosw=0, alt=1)
pose("hp_x_cut", "hp_kneel", T=10, uaf=20, faf=10, sw=10, nosw=0, alt=1)
pose("hp_x_guard", T=12, H=4, uaf=120, faf=60, sw=72, grip=0, uab=120, fab=40,
     thf=140, shf=182, thb=220, shb=200, alt=1, nosw=0)
pose("hp_x_thrust_wind", "hp_x_guard", T=-8, uaf=230, faf=150, sw=92)
pose("hp_x_thrust", "hp_x_guard", T=30, H=16, uaf=86, faf=90, sw=90,
     thf=112, shf=176, thb=240, shb=232)
pose("hp_x_over_wind", "hp_x_guard", T=-8, uaf=0, faf=-30, sw=-60, sq=0.05)
pose("hp_x_over", "hp_x_guard", T=30, H=18, uaf=118, faf=140, sw=145,
     thf=114, shf=176, thb=238, shb=228, sq=-0.05)
pose("hp_x_side_wind", "hp_x_guard", T=-10, uaf=225, faf=-20, sw=-90)
pose("hp_x_side", "hp_x_guard", T=24, H=12, uaf=100, faf=96, sw=96,
     thf=118, shf=176, thb=238, shb=226)
pose("hp_x_bash", "hp_x_guard", T=26, H=10, uaf=200, faf=160, sw=110, uab=95, fab=80,
     thf=112, shf=176, thb=240, shb=232)
pose("hp_x_hurt", "hp_x_guard", T=-14, H=-16, uaf=170, faf=150, sw=150)
pose("hp_victory", T=-4, H=-12, uaf=20, faf=5, sw=5, grip=0, uab=110, fab=30,
     thf=150, shf=182, thb=212, shb=196, alt=1, nosw=0)

BRONZE = "#c9973a"


def build(drawn=True, look=False):
    ids = ["B", "A"]
    T = {"A": Track(facing=1), "B": Track(facing=-1)}
    X = {}
    ev = []

    def E(t, kind, **kw):
        ev.append((t, kind, kw))

    def A(t, name, x=None, e="io", **kw):
        if x is None:
            x = X["A"]
        X["A"] = x
        T["A"].key(t, name, x, e, **kw)

    def B(t, name, x=None, e="io", **kw):
        if x is None:
            x = X["B"]
        X["B"] = x
        T["B"].key(t, name, x, e, **kw)

    def stop(t, d):
        E(t, "hitstop", dur=d)

    if look:
        T["A"].key(0, "rt_rest", -120)
        T["B"].key(0, "hp_rest", 120)
        T["A"].key(0.8, "rt_rest", -120)
        T["B"].key(0.8, "hp_rest", 120)
        T["B"].key(1.2, "hp_guard", 150)
        T["A"].key(1.2, "rt_guard", -150)
        T["A"].key(1.45, "rt_cast_wind", -160, "back")
        T["A"].key(1.62, "rt_cast", -130, "snap")
        T["A"].key(2.2, "rt_cast", -132)
        T["B"].key(3, "hp_guard", 150)
        ev.append((1.0, "net", dict(mode="spin")))
        ev.append((1.62, "net", dict(mode="cast", dur=0.3, on="B", at="head")))
        ev.append((2.3, "net", dict(mode="pull", on="B")))
        ev.append((2.6, "cloak", dict(who="B")))
        return dict(fighters=[("B", T["B"], SPARTAN), ("A", T["A"], GLAD)], events=ev, end=3.6,
                    title=(("GLADIATOR", "#b07443"), ("SPARTAN", "#a3161d")),
                    springy=True, fluid=True, drawn=drawn, theme="arena")

    # =========================================================== 0-4 intro
    bx = 190
    B(0.0, "hp_rest", bx)
    B(1.9, "hp_rest", bx, T=4, H=-4)
    ax = -600
    A(0.0, "rt_walk1", ax, uaf=160, faf=120, sw=4, T=4)
    for i in range(8):
        tt = 0.34 * (i + 1)
        ax += 34
        A(tt, "rt_walk2" if i % 2 == 0 else "rt_walk1", ax, uaf=160, faf=120, sw=4, T=4)
        E(tt, "step", who="A", v=0.35)
    E(0.0, "crowd", v=1.0, dur=4.5)
    E(0.05, "drum", v=0.7)
    E(0.3, "horn", v=0.9)
    E(1.3, "net", mode="spin", speed=13)
    E(1.3, "twirl", dur=1.4, v=0.6)
    for k_ in range(3):
        A(1.36 + k_ * 0.34, "rt_walk1" if k_ % 2 else "rt_walk2", None, uab=40 + 30 * (k_ % 2), fab=-10,
          uaf=160, faf=120, sw=4, T=4)
    # the spartan throws off his cloak, takes up the aspis, levels the dory
    B(2.15, "hp_unclasp", bx, "io")
    B(2.42, "hp_unclasp", bx + 2, "io", T=-2)
    B(2.62, "hp_fling", bx + 4, "snap")
    E(2.60, "cloak", who="B", vx=80, dur=0.8)
    E(2.60, "swoosh", v=0.7)
    B(2.95, "hp_rest", bx + 4, "out", T=0)
    B(3.30, "hp_guard", bx, "out", sq=-0.08)
    E(3.25, "shieldbang", by="B", on="A", v=0.6)
    A(3.05, "rt_guard", ax + 6, "io")
    ax += 6                                         # -322
    E(2.75, "net", mode="hold")
    E(3.45, "banner", text="FIGHT!")
    E(3.45, "fight")
    E(0.0, "frame", ids=["B"])
    E(1.0, "frame", ids=["A", "B"])

    # =========================================================== 4-8 reach
    # spacing: neutral hips ~330-370 apart (the dory rides high, the trident
    # low, so the points don't cross); every strike lunges in to reach.
    for i, (xa_, xb_) in enumerate(((-270, 172), (-215, 152))):
        tt = 3.75 + 0.26 * i
        A(tt, "rt_walk2" if i % 2 == 0 else "rt_walk1", xa_)
        E(tt, "step", who="A", v=0.5)
        B(tt + 0.08, "hp_walk2" if i % 2 == 0 else "hp_walk1", xb_)
        E(tt + 0.08, "step", who="B", v=0.6)
    # jab 1 + 2 at the legs: the shield drops to take them
    for i, j in enumerate((4.55, 5.05)):
        A(j - 0.20, "rt_jab_wind", -225, "back")
        A(j, "rt_jab", -112, "snap", sw=112)
        A(j + 0.28, "rt_guard", -205, "out")
        B(j - 0.14, "hp_guard", 152 + 6 * i, "io")
        B(j - 0.02, "hp_shield_low", 150 + 6 * i, "snap")
        B(j + 0.12, "hp_shield_low", 160 + 6 * i, "out", T=14)
        E(j, "shieldhit", by="A", on="B", v=0.9)
        E(j - 0.05, "thrust", v=0.7)
        stop(j, 0.05)
    # the spartan's thrust at his face skids off the galerus as he ducks
    t1 = 5.75
    B(t1 - 0.36, "hp_guard", 168, "io")
    B(t1 - 0.18, "hp_thrust_wind", 176, "back")
    B(t1, "hp_thrust", 48, "snap", sw=100)
    E(t1 - 0.04, "thrust", v=1.0)
    A(t1 - 0.30, "rt_guard", -205, "io")
    A(t1 - 0.06, "rt_duck", -212, "snap")
    E(t1, "armor", by="B", on="A", v=1.0)
    stop(t1, 0.06)
    A(t1 + 0.18, "rt_duck", -245, "out")
    B(t1 + 0.22, "hp_thrust", 56, "out", T=18)
    B(t1 + 0.48, "hp_guard", 140, "io")
    # overhead trident swing, parried on the raised dory: shafts cross in an X
    c1 = t1 + 0.80
    A(t1 + 0.40, "rt_guard", -235, "io")
    A(c1 - 0.22, "rt_over_wind", -240, "back")
    A(c1, "rt_over", -100, "snap", sw=72)
    B(c1 - 0.10, "hp_guard", 140, "io")
    B(c1 - 0.01, "hp_parry", 146, "snap", sw=40)
    E(c1, "clash", v=1.2, big=True)
    stop(c1, 0.08)
    B(c1 + 0.08, "hp_parry", 162, "snap", T=-14, sw=36)
    A(c1 + 0.25, "rt_over", -118, "out", T=10, sw=80)
    A(c1 + 0.50, "rt_guard", -175, "io")
    B(c1 + 0.45, "hp_guard", 150, "io")
    # the spartan presses: shield bash forward, he hops back out of it
    pb = c1 + 0.85
    B(pb - 0.18, "hp_guard", 156, "back", sq=-0.1)
    B(pb, "hp_bash", 70, "snap")
    E(pb - 0.03, "zip", v=0.6)
    A(pb - 0.14, "crouch", -185, "back", sw=80, grip=0, uab=200, fab=170, sq=-0.12)
    A(pb + 0.05, "jump_tuck", -235, "out", air=40, sw=80, grip=0, uaf=120, faf=70, uab=200, fab=170)
    A(pb + 0.25, "rt_guard", -265, "in", sq=-0.12)
    E(pb + 0.25, "ground", x=-265, v=0.4)
    B(pb + 0.40, "hp_guard", 80, "out")
    # =========================================================== 8-11 net 1
    n1 = pb + 1.05
    A(pb + 0.55, "rt_walk1", -275)
    E(pb + 0.55, "net", mode="spin", speed=14)
    E(pb + 0.55, "twirl", dur=0.9, v=0.8)
    A(pb + 0.80, "rt_walk2", -270, uab=40, fab=-10)
    A(n1 - 0.20, "rt_cast_wind", -282, "back")
    A(n1, "rt_cast", -240, "snap")
    B(pb + 0.80, "hp_walk1", 72)
    B(n1 + 0.12, "hp_guard", 70, "back", sq=-0.1)
    B(n1 + 0.28, "hp_shield_low", 44, "snap", T=30)
    E(n1, "net", mode="cast", dur=0.30, wrap=False, x=-20, arc=30)
    E(n1, "netthrow", v=1.0)
    E(n1 + 0.30, "netland", v=1.0)
    E(n1 + 0.30, "dust", x=-20, v=0.5)
    # he reels the net in while backing off; the spartan rushes the gap and
    # the dory grazes his thigh
    E(n1 + 0.45, "net", mode="reel", dur=0.62)
    E(n1 + 0.45, "netdrag", v=0.8, dur=0.6)
    A(n1 + 0.40, "rt_reel", -255, "io")
    A(n1 + 0.62, "rt_reel", -280, "io", thf=200, shf=188, thb=162, shb=176)
    th = n1 + 0.78
    B(n1 + 0.55, "hp_walk2", 0)
    E(n1 + 0.55, "step", who="B", v=0.7)
    B(th - 0.14, "hp_thrust_wind", -10, "back")
    B(th, "hp_thrust_low", -85, "snap")
    E(th - 0.04, "thrust", v=1.0)
    A(th - 0.04, "rt_reel", -285, "io")
    A(th + 0.02, "recoil", -300, "snap", sw=60, grip=0)
    E(th, "hit", by="B", on="A", v=1.0, dmg=10, limb=("knf", "hip", 0.45), blood=12)
    stop(th, 0.07)
    A(th + 0.30, "stagger", -350, "out", sw=70, grip=0)
    B(th + 0.25, "hp_thrust_low", -76, "out", T=20)
    B(th + 0.55, "hp_guard", -55, "io")
    A(th + 0.60, "rt_guard", -345, "io")
    # =========================================================== 11-15 net 2
    # standoff: they circle, he whirls the net again
    s2 = th + 0.95
    A(s2, "rt_walk1", -340)
    E(s2, "net", mode="spin", speed=12)
    E(s2, "twirl", dur=1.1, v=0.8)
    E(s2, "crowd", v=0.7, dur=2.0)
    A(s2 + 0.35, "rt_walk2", -332, uab=40, fab=-10)
    A(s2 + 0.70, "rt_walk1", -326, uab=60, fab=-5)
    B(s2 + 0.20, "hp_walk1", -58)
    B(s2 + 0.55, "hp_walk2", -64)
    B(s2 + 0.90, "hp_guard", -64, "io")
    c2 = s2 + 1.20
    A(c2 - 0.20, "rt_cast_wind", -336, "back")
    A(c2, "rt_cast", -300, "snap", uab=60, fab=40)
    E(c2, "net", mode="cast", dur=0.26, on="B", at="weapon", arc=55)
    E(c2, "netthrow", v=1.1)
    B(c2 - 0.04, "hp_shield_high", -60, "io")
    wr = c2 + 0.26
    E(wr, "netwrap", v=1.0)
    E(wr + 0.05, "ooh", v=1.0)
    B(wr + 0.04, "hp_netted", -56, "snap")
    E(wr + 0.04, "flinch", who="B", v=0.8)
    B(wr + 0.30, "hp_netted", -62, "io", T=26, uaf=60, faf=-10)
    # the yank: he hauls on the drawcord and drags him onto one knee; the
    # dory slips out of the tangled hand
    yk = wr + 0.55
    A(yk - 0.12, "rt_cast", -302, "io")
    A(yk, "rt_yank", -334, "snap")
    E(yk, "net", mode="pull", on="B", at="weapon")
    E(yk, "netyank", v=1.2)
    B(yk + 0.04, "hp_netted", -96, "snap", T=50, H=60)
    B(yk + 0.30, "hp_kneel", -120, "in", sq=-0.1)
    E(yk + 0.30, "thud", v=0.8)
    E(yk + 0.30, "dust", x=-120, v=0.6)
    E(yk + 0.30, "prop", id="dory", style=SPARTAN,
      keys=[(yk + 0.30, "held", "B"), (yk + 0.58, -150, 4, 182)], until=1e9)
    E(yk + 0.58, "swordland", v=0.7)
    # two-handed downward stab at his neck: he throws the aspis over himself
    # and the prongs bite into the bronze
    sd = yk + 0.95
    A(yk + 0.40, "rt_two", -345, "io")
    E(yk + 0.40, "net", mode="pull", on="B", at="weapon")
    A(sd - 0.24, "rt_stab_wind", -352, "back")
    A(sd, "rt_stab", -322, "snap")
    E(sd - 0.04, "thrust", v=1.1)
    B(sd - 0.20, "hp_kneel", -120, "io", T=30)
    B(sd - 0.04, "hp_kneel_cover", -116, "snap")
    E(sd, "shieldhit", by="A", on="B", v=1.4, big=True)
    stop(sd, 0.12)
    E(sd + 0.05, "gasp", v=1.0)
    E(sd, "slowmo", a0=sd - 0.08, a1=sd + 0.10, rate=0.35)
    # he can't pull it out; the spartan twists the shield and tears the
    # trident out of his hands, flinging it away behind him
    A(sd + 0.20, "rt_tug", -328, "io")
    A(sd + 0.45, "rt_tug", -334, "io", T=-24)
    B(sd + 0.20, "hp_kneel_cover", -118, "io", T=20)
    B(sd + 0.45, "hp_kneel_cover", -120, "io", T=26)
    tw = sd + 0.62
    B(tw, "hp_twist", -124, "snap")
    E(tw, "zip", v=0.9)
    A(tw - 0.02, "rt_tug", -332, "io")
    A(tw + 0.04, "rt_lost", -318, "snap")
    E(sd, "prop", id="trident", style=GLAD, arc=110,
      keys=[(tw, "stuck", "B", 345), (tw + 0.55, -560, 4, 350)], until=1e9)
    # ... and while he stumbles in, the shield rim smashes into him
    bs = tw + 0.28
    A(bs - 0.06, "rt_lost", -300, "io")
    B(bs - 0.10, "hp_kneel", -122, "back", uab=150, fab=170)
    B(bs, "hp_kneel", -150, "snap", uab=95, fab=80, T=40)
    E(bs, "hit", by="B", on="A", part="hab", v=1.2, dmg=0)
    stop(bs, 0.07)
    A(bs + 0.02, "recoil", -312, "snap", nosw=1, grip=0)
    A(bs + 0.25, "tumble", -365, "out", air=40, rot=-120, nosw=1)
    A(bs + 0.48, "crouch", -410, "in", rot=-360, nosw=1, sq=-0.12)
    E(bs + 0.48, "ground", x=-410, v=0.6)
    E(bs + 0.48, "skid", x=-410, v=0.6)
    # he draws the xiphos and cuts himself out of the net
    xd = bs + 0.45
    B(xd - 0.10, "hp_kneel", -136, "io")
    B(xd + 0.08, "hp_x_draw", -136, "snap")
    E(xd + 0.06, "draw", v=1.0)
    cut = xd + 0.36
    B(cut, "hp_x_cut", -134, "snap")
    E(cut, "net", mode="gone", x=-175)
    E(cut, "netcut", v=1.0)
    E(cut, "swoosh", v=0.8)
    B(cut + 0.40, "hp_x_guard", -120, "out", sq=0.06)
    A(bs + 0.80, "rt_p_guard", -405, "io", alt=0, nosw=1, uab=180, fab=110)
    A(cut + 0.14, "rt_p_guard", -400, "snap")
    E(cut + 0.12, "draw", v=0.8)
    E(cut + 0.05, "crowd", v=0.9, dur=1.6)

    # =========================================================== 16-21 knife fight
    k0 = cut + 0.75
    A(k0 - 0.30, "rt_p_guard", -345, "io", thf=160, shf=186, thb=200, shb=212)
    B(k0 - 0.30, "hp_x_guard", -140, "io", thf=160, shf=186, thb=200, shb=212)
    # 1: xiphos thrust over the shield, beaten aside with the pugio
    k1 = k0 + 0.10
    B(k1 - 0.15, "hp_x_thrust_wind", -135, "back")
    B(k1, "hp_x_thrust", -175, "snap")
    A(k1 - 0.08, "rt_p_guard", -345, "io")
    A(k1 - 0.01, "rt_p_parry", -350, "snap")
    E(k1, "clash", v=1.0)
    stop(k1, 0.05)
    A(k1 + 0.10, "rt_p_parry", -365, "out")
    # 2: pugio slash, taken on the aspis
    k2 = k1 + 0.36
    B(k1 + 0.18, "hp_x_guard", -165, "io")
    A(k2 - 0.14, "rt_p_wind", -372, "back")
    A(k2, "rt_p_slash", -300, "snap")
    B(k2 - 0.03, "hp_x_guard", -167, "snap", uab=110, fab=60, T=-6)
    E(k2, "shieldhit", by="A", on="B", v=0.9)
    stop(k2, 0.05)
    A(k2 + 0.14, "rt_p_slash", -318, "out")
    # 3: overhead xiphos, parried high with the pugio
    k3 = k2 + 0.38
    B(k3 - 0.16, "hp_x_over_wind", -150, "back")
    B(k3, "hp_x_over", -180, "snap")
    # (he sways back out of it: the cut whistles past his face)
    A(k3 - 0.12, "rt_p_guard", -322, "io")
    A(k3 - 0.02, "rt_p_guard", -352, "snap", T=-24, H=-20, sq=0.05)
    E(k3 - 0.03, "swoosh", v=1.0)
    E(k3, "ooh", v=0.8)
    A(k3 + 0.16, "rt_p_guard", -350, "out", T=-10)
    # 4: he ducks the side cut and slices the spartan's sword arm
    k4 = k3 + 0.45
    B(k3 + 0.22, "hp_x_guard", -175, "io")
    B(k4 - 0.16, "hp_x_side_wind", -168, "back")
    B(k4 - 0.02, "hp_x_side", -190, "snap")
    A(k4 - 0.14, "rt_p_low", -352, "back")
    A(k4 + 0.06, "rt_p_slash", -322, "snap", T=34, uaf=60, faf=40, sw=60)
    E(k4 + 0.06, "hit", by="A", on="B", v=1.1, dmg=15, limb=("elf", "haf", 0.5), blood=14)
    stop(k4 + 0.06, 0.07)
    B(k4 + 0.08, "hp_x_hurt", -174, "snap")
    E(k4 + 0.08, "flinch", who="B", v=1.0)
    B(k4 + 0.36, "hp_x_guard", -160, "out")
    A(k4 + 0.30, "rt_p_guard", -325, "out")
    # 5: the shield bash sends him sprawling, back toward his trident
    k5 = k4 + 0.75
    B(k5 - 0.20, "hp_x_guard", -154, "back", sq=-0.1)
    B(k5, "hp_x_bash", -232, "snap")
    E(k5 - 0.04, "zip", v=0.8)
    A(k5 - 0.10, "rt_p_slash", -318, "io")
    E(k5, "hit", by="B", on="A", part="hab", v=1.3, dmg=0, big=True)
    stop(k5, 0.08)
    A(k5 + 0.02, "recoil", -340, "snap", alt=1)
    A(k5 + 0.30, "tumble", -440, "out", air=50, rot=-150, alt=1)
    A(k5 + 0.56, "fallen", -500, "in", rot=-360, alt=1, nosw=1)
    E(k5 + 0.56, "thud", v=1.0)
    E(k5 + 0.56, "dust", x=-500, v=0.9)
    B(k5 + 0.30, "hp_x_bash", -238, "out", T=14)
    B(k5 + 0.60, "hp_x_guard", -242, "io")
    bx = -242
    # =========================================================== 21-25 the end
    # he rolls to the trident, snatches it up and leaps at the spartan; the
    # spartan steps inside the prongs and takes his head with the xiphos
    g0 = k5 + 0.95
    A(g0, "rt_grab", -540, "io", rot=-360)
    E(g0 + 0.20, "catch", v=0.8)
    E(g0 + 0.20, "prop_end", id="trident")
    A(g0 + 0.25, "rt_grab", -545, "io", rot=-360, nosw=0, alt=0, grip=1, sw=60)
    ax = -545
    A(g0 + 0.50, "crouch", ax + 20, "io", rot=-360, sw=150, grip=1, uaf=20, faf=0, sq=-0.16)
    B(g0 + 0.20, "hp_x_guard", bx - 20, "io", thf=160, shf=186, thb=200, shb=212)
    B(g0 + 0.50, "hp_x_guard", bx - 40, "io")
    bx -= 40                                        # -300
    lp = g0 + 0.62
    # he charges with the trident levelled; the aspis turns the prongs up and
    # the spartan steps in under them
    A(lp - 0.10, "rt_two", ax + 30, "back", rot=-360, sq=-0.12)
    E(lp - 0.04, "zip", v=1.0)
    A(lp + 0.12, "run1", ax + 50, "io", rot=-360, sw=90, grip=1, uaf=120, faf=80)
    E(lp + 0.12, "step", who="A", v=0.8)
    df = lp + 0.26
    A(df, "rt_jab", ax + 75, "snap", rot=-360, sw=92, grip=1)
    E(df - 0.03, "thrust", v=1.1)
    B(df - 0.12, "hp_x_guard", bx - 24, "io")
    B(df, "hp_x_guard", bx - 28, "snap", uab=60, fab=-20, T=-4)
    E(df, "shieldhit", by="A", on="B", v=1.2)
    stop(df, 0.05)
    tk = df + 0.20
    A(tk - 0.08, "rt_jab", ax + 98, "io", rot=-360, sw=40, grip=1, T=10, H=-10)
    E(tk - 0.14, "slowmo", a0=tk - 0.14, a1=tk + 0.06, rate=0.3)
    B(tk - 0.10, "hp_x_side_wind", bx - 50, "back", uab=150, fab=170)
    B(tk, "hp_x_side", bx - 88, "snap", sw=88, uab=215, fab=245, T=30)
    E(tk, "decap", by="B", who="A")
    E(tk + 0.01, "kill", song=True)
    E(tk + 0.10, "wow", v=1.0)
    E(3.6, "song", name="song_rave", drop=16.07, drop_at=tk, duck_at=tk - 1.3,
      pre=0.34, duck=0.12, post=0.95)
    stop(tk, 0.10)
    bx -= 88
    ax += 100
    A(tk + 0.02, "rt_jab", ax + 4, "io", rot=-360, sw=40, grip=1, T=10, H=-10, headless=1)
    fz = tk + 0.12
    E(fz, "freezeframe", dur=1.2, zoom=0.18, x=bx - 40)
    A(fz + 0.30, "kneel", ax - 25, "out", rot=-360, headless=1, grip=0, nosw=1)
    A(fz + 0.75, "fallen", ax - 60, "in", rot=-360, headless=1, nosw=1)
    E(fz + 0.30, "prop", id="trident2", style=GLAD,
      keys=[(fz + 0.30, "held", "A"), (fz + 0.70, ax - 10, 4, 10)], until=1e9)
    E(fz + 0.75, "thud", v=1.0)
    E(fz + 0.75, "dust", x=ax - 60, v=1.0)
    E(fz + 0.75, "swordland", v=0.6)
    B(fz + 0.30, "hp_x_side", bx - 6, "out", T=10, uab=200, fab=220)
    B(fz + 0.90, "hp_x_guard", bx, "io")
    B(fz + 1.60, "hp_victory", bx + 6, "snap", sq=0.06)
    E(fz + 1.60, "shieldbang", by="B", on="A", v=0.8)
    E(fz + 1.60, "crowd", v=1.2, dur=3.0)
    E(fz + 1.80, "winner", name="SPARTAN WINS", color="#a3161d")
    end = fz + 4.0
    B(end, "hp_victory", bx + 6, T=-2)
    for w in ids:
        T[w].key(end, T[w].keys[-1][1], T[w].keys[-1][2])
    return dict(fighters=[("B", T["B"], SPARTAN), ("A", T["A"], GLAD)],
                events=ev, end=end,
                title=(("GLADIATOR", "#b07443"), ("SPARTAN", "#a3161d")),
                springy=True, fluid=True, drawn=drawn, theme="arena", red_hits=True,
                clear_hands=30)
