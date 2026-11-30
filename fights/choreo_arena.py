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
            alt_kind="pugio", alt_blade=24, ghost="#c58a5a", trail="#f3e2c8", limb=8.5,
            smear_from=0.6, smear_a=0.42, trail_a=0.45, trail_from=0.55,
            size=1.0, springs={"sw": (60, 0.62)})
SPARTAN = dict(name="SPARTAN", kit="hoplite", body=SKIN_S, back="#a06e48", outline="#20140c",
               hair="#2a1a10", locks="#2a1a10", crest="#a3161d", shield="aspis",
               sword="spear", spear_kind="dory", blade=146, butt=84, head_len=28,
               wood="#a77a48", steel="#d9dde0", alt_kind="xiphos", alt_blade=50,
               ghost="#d9a060", trail="#f3e2c8", limb=8.5,
               smear_from=0.6, smear_a=0.42, trail_a=0.45, trail_from=0.55, size=1.04, cloak=True,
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

# v2: extra exchanges
pose("rt_parry", "rt_guard", T=-6, H=-6, uaf=70, faf=20, sw=40)
pose("rt_parry_lo", "rt_guard", T=4, H=2, uaf=110, faf=70, sw=80, grip=1, uab=150, fab=110)
pose("rt_jab_hi", "rt_jab", T=24, H=12, uaf=80, faf=78, sw=80)
pose("rt_two_jab", "rt_jab", grip=1, uab=120, fab=95)
pose("rt_two_parry", "rt_two", T=-6, H=-6, uaf=70, faf=15, sw=35, uab=100, fab=40)
pose("rt_kick_p", "kick", alt=1, grip=0, uaf=130, faf=60, sw=72, uab=200, fab=170)
pose("hp_x_parry", "hp_x_guard", T=-6, H=-6, uaf=70, faf=10, sw=25)
pose("hp_x_shield_hi", "hp_x_guard", T=-4, H=-8, uab=60, fab=0)
pose("hp_x_shield_lo", "hp_x_guard", T=22, H=16, uab=150, fab=120, thf=125, shf=180, thb=232, shb=214)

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
    # =========================================================== 8-14 spear duel (v2)
    P = pb + 0.40
    A(P + 0.30, "rt_walk1", -258)
    E(P + 0.30, "step", who="A", v=0.5)
    B(P + 0.35, "hp_walk1", 66)
    E(P + 0.35, "step", who="B", v=0.6)
    A(P + 0.62, "rt_guard", -250, "io")
    B(P + 0.66, "hp_guard", 60, "io")
    # dory at his face: he beats it up with the trident shaft
    d1 = P + 1.00
    B(d1 - 0.20, "hp_thrust_wind", 68, "back")
    B(d1, "hp_thrust", 12, "snap", sw=96)
    E(d1 - 0.04, "thrust", v=0.9)
    A(d1 - 0.10, "rt_guard", -252, "io")
    A(d1 - 0.01, "rt_parry", -258, "snap")
    E(d1, "clash", v=1.0)
    stop(d1, 0.06)
    A(d1 + 0.12, "rt_parry", -272, "out", T=-12)
    B(d1 + 0.18, "hp_thrust", 24, "out", T=16)
    # straight back in: a second thrust, and he drops under it
    d2 = d1 + 0.44
    B(d2 - 0.16, "hp_thrust_wind", 40, "back")
    B(d2, "hp_thrust", -40, "snap", sw=94)
    E(d2 - 0.04, "thrust", v=1.0)
    A(d2 - 0.10, "rt_guard", -290, "io")
    A(d2 - 0.03, "rt_guard", -350, "snap", T=-24, H=-22, sq=0.05)
    E(d2 - 0.02, "swoosh", v=0.9)
    E(d2 + 0.04, "ooh", v=0.8)
    B(d2 + 0.20, "hp_thrust", -30, "out", T=14)
    B(d2 + 0.40, "hp_guard", 14, "io")
    # from the crouch: trident at the shins, then at the face; the aspis
    # drops, then jumps up to meet each one
    d3 = d2 + 0.46
    A(d3 - 0.16, "rt_jab_wind", -330, "back")
    A(d3, "rt_jab", -246, "snap", sw=112)
    E(d3 - 0.04, "thrust", v=0.8)
    B(d3 - 0.12, "hp_guard", 14, "io")
    B(d3 - 0.02, "hp_shield_low", 16, "snap")
    E(d3, "shieldhit", by="A", on="B", v=1.0)
    stop(d3, 0.05)
    A(d3 + 0.16, "rt_guard", -290, "out")
    B(d3 + 0.14, "hp_shield_low", 26, "out", T=14)
    d4 = d3 + 0.40
    A(d4 - 0.14, "rt_jab_wind", -310, "back")
    A(d4, "rt_jab_hi", -240, "snap")
    E(d4 - 0.04, "thrust", v=0.9)
    B(d4 - 0.10, "hp_guard", 24, "io")
    B(d4 - 0.02, "hp_shield_high", 22, "snap")
    E(d4, "shieldhit", by="A", on="B", v=1.1)
    stop(d4, 0.06)
    A(d4 + 0.18, "rt_guard", -290, "out")
    B(d4 + 0.16, "hp_shield_high", 36, "out", T=-12)
    B(d4 + 0.36, "hp_guard", 40, "io")
    # the spartan lunges again: the dory catches between the prongs and they
    # strain over the bind
    d5 = d4 + 0.62
    B(d5 - 0.18, "hp_thrust_wind", 60, "back")
    B(d5, "hp_thrust", -5, "snap", sw=95)
    E(d5 - 0.04, "thrust", v=1.0)
    A(d5 - 0.10, "rt_guard", -280, "io")
    A(d5 - 0.01, "rt_parry_lo", -272, "snap")
    E(d5, "clash", v=1.2, big=True)
    stop(d5, 0.08)
    E(d5 + 0.05, "ooh", v=0.9)
    A(d5 + 0.20, "rt_parry_lo", -268, "io", T=12)
    B(d5 + 0.20, "hp_thrust", -8, "io", T=30)
    A(d5 + 0.45, "rt_parry_lo", -272, "io", T=16, sq=-0.06)
    B(d5 + 0.45, "hp_thrust", -4, "io", T=32, sq=-0.06)
    E(d5 + 0.30, "zip", v=0.5)
    # he wrenches the dory free and rams the aspis into him
    d6 = d5 + 0.78
    B(d6 - 0.18, "hp_guard", -10, "back", sq=-0.1)
    B(d6, "hp_bash", -80, "snap")
    E(d6 - 0.04, "zip", v=0.8)
    A(d6 - 0.12, "rt_guard", -255, "io", thf=160, shf=186, thb=200, shb=212)
    E(d6, "hit", by="B", on="A", part="hab", v=1.2, dmg=0)
    stop(d6, 0.07)
    A(d6 + 0.02, "recoil", -268, "snap", sw=60, grip=0)
    A(d6 + 0.30, "stagger", -345, "out", sw=70, grip=0)
    E(d6 + 0.30, "step", who="A", v=0.7)
    B(d6 + 0.30, "hp_bash", -74, "out", T=14)
    B(d6 + 0.55, "hp_guard", -40, "io")
    A(d6 + 0.55, "rt_guard", -350, "io")
    # he answers with a spinning overhead swing: the aspis takes it high
    d7 = d6 + 0.95
    A(d7 - 0.22, "rt_over_wind", -362, "back")
    A(d7, "rt_over", -255, "snap", sw=90)
    E(d7 - 0.05, "swoosh", v=1.0, heavy=True)
    B(d7 - 0.12, "hp_guard", 2, "io")
    B(d7 - 0.02, "hp_shield_high", 0, "snap")
    E(d7, "shieldhit", by="A", on="B", v=1.4, big=True)
    stop(d7, 0.09)
    E(d7 + 0.05, "ooh", v=1.0)
    B(d7 + 0.14, "hp_shield_high", 20, "out", T=-16, H=-14)
    A(d7 + 0.22, "rt_over", -270, "out", T=12, sw=96)
    A(d7 + 0.45, "rt_guard", -315, "io")
    B(d7 + 0.40, "hp_guard", 30, "io")
    # the dory sweeps at his legs; he hops it and stabs at the shoulder
    d8 = d7 + 0.70
    B(d8 - 0.16, "hp_thrust_wind", 36, "back")
    B(d8, "hp_thrust_low", -60, "snap")
    E(d8 - 0.04, "thrust", v=1.0)
    A(d8 - 0.14, "crouch", -322, "back", sw=96, grip=0, uaf=130, faf=85, uab=200, fab=170, sq=-0.12)
    A(d8 - 0.02, "jump_tuck", -345, "out", air=55, sw=96, grip=0, uaf=120, faf=80, uab=200, fab=170)
    E(d8 - 0.02, "swoosh", v=0.8)
    A(d8 + 0.20, "rt_guard", -355, "in", sq=-0.12)
    E(d8 + 0.20, "ground", x=-355, v=0.5)
    B(d8 + 0.20, "hp_thrust_low", -50, "out", T=22)
    B(d8 + 0.36, "hp_guard", -20, "io")
    d9 = d8 + 0.58
    A(d9 - 0.14, "rt_jab_wind", -362, "back")
    A(d9, "rt_jab_hi", -265, "snap", sw=76)
    E(d9 - 0.04, "thrust", v=1.0)
    B(d9 - 0.06, "hp_guard", -22, "io", uab=150, fab=110)
    E(d9, "armor", by="A", on="B", v=1.1)
    stop(d9, 0.07)
    B(d9 + 0.04, "hp_guard", 4, "snap", T=-14, H=-12)
    E(d9 + 0.04, "flinch", who="B", v=0.8)
    A(d9 + 0.20, "rt_jab_hi", -280, "out")
    # both give ground and reset
    pb = d9 + 0.40
    A(pb, "rt_walk2", -262, "io")
    E(pb, "step", who="A", v=0.4)
    A(pb + 0.25, "rt_guard", -265, "io")
    B(pb + 0.10, "hp_walk2", 20, "io")
    E(pb + 0.10, "step", who="B", v=0.5)
    B(pb + 0.40, "hp_guard", 80, "io")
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
    # bleeding and angry, he hammers the aspis: low, high, low (v2)
    f1 = th + 1.00
    for i, (pz, hi) in enumerate((("rt_jab", 0), ("rt_jab_hi", 1), ("rt_jab", 0))):
        tj = f1 + 0.34 * i
        bxj = -50 + 10 * i
        A(tj - 0.14, "rt_jab_wind", -372 + 6 * i, "back")
        A(tj, pz, bxj - 262, "snap", **({} if hi else {"sw": 112}))
        E(tj - 0.04, "thrust", v=0.9)
        B(tj - 0.10, "hp_guard", bxj, "io")
        B(tj - 0.02, "hp_shield_high" if hi else "hp_shield_low", bxj, "snap")
        E(tj, "shieldhit", by="A", on="B", v=1.0 + 0.1 * i)
        stop(tj, 0.05)
        A(tj + 0.15, "rt_guard", -335 + 6 * i, "out")
        B(tj + 0.12, "hp_shield_high" if hi else "hp_shield_low", bxj + 10, "out")
    E(f1 + 0.70, "crowd", v=0.9, dur=1.5)
    # the spartan's counter-thrust: he leans back out of reach
    f4 = f1 + 1.05
    B(f4 - 0.30, "hp_guard", -26, "io")
    B(f4 - 0.16, "hp_thrust_wind", -20, "back")
    B(f4, "hp_thrust", -95, "snap", sw=92)
    E(f4 - 0.04, "thrust", v=1.0)
    A(f4 - 0.12, "rt_guard", -315, "io")
    A(f4 - 0.02, "rt_guard", -372, "snap", T=-24, H=-22, sq=0.05)
    E(f4 - 0.02, "swoosh", v=0.9)
    A(f4 + 0.20, "rt_guard", -360, "out", T=-6)
    B(f4 + 0.22, "hp_thrust", -85, "out", T=18)
    B(f4 + 0.42, "hp_guard", -55, "io")
    A(f4 + 0.45, "rt_guard", -345, "io")
    th = f4 - 0.15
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
    B(k0 - 0.30, "hp_x_guard", -105, "io", thf=160, shf=186, thb=200, shb=212)
    # 1: xiphos thrust over the shield, beaten aside with the pugio
    k1 = k0 + 0.10
    B(k1 - 0.15, "hp_x_thrust_wind", -100, "back")
    B(k1, "hp_x_thrust", -140, "snap")
    A(k1 - 0.08, "rt_p_guard", -345, "io")
    A(k1 - 0.01, "rt_p_parry", -350, "snap")
    E(k1, "clash", v=1.0)
    stop(k1, 0.05)
    A(k1 + 0.10, "rt_p_parry", -365, "out")
    # 2: pugio slash, taken on the aspis
    k2 = k1 + 0.36
    B(k1 + 0.18, "hp_x_guard", -130, "io")
    A(k2 - 0.14, "rt_p_wind", -372, "back")
    A(k2, "rt_p_slash", -300, "snap")
    B(k2 - 0.03, "hp_x_guard", -132, "snap", uab=110, fab=60, T=-6)
    E(k2, "shieldhit", by="A", on="B", v=0.9)
    stop(k2, 0.05)
    A(k2 + 0.14, "rt_p_slash", -318, "out")
    # 3: overhead xiphos, parried high with the pugio
    k3 = k2 + 0.38
    B(k3 - 0.16, "hp_x_over_wind", -115, "back")
    B(k3, "hp_x_over", -145, "snap")
    # (he sways back out of it: the cut whistles past his face)
    A(k3 - 0.12, "rt_p_guard", -322, "io")
    A(k3 - 0.02, "rt_p_guard", -352, "snap", T=-24, H=-20, sq=0.05)
    E(k3 - 0.03, "swoosh", v=1.0)
    E(k3, "ooh", v=0.8)
    A(k3 + 0.16, "rt_p_guard", -350, "out", T=-10)
    # 4: he ducks the side cut and slices the spartan's sword arm
    k4 = k3 + 0.45
    B(k3 + 0.22, "hp_x_guard", -140, "io")
    B(k4 - 0.16, "hp_x_side_wind", -133, "back")
    B(k4 - 0.02, "hp_x_side", -155, "snap")
    A(k4 - 0.14, "rt_p_low", -352, "back")
    A(k4 + 0.06, "rt_p_slash", -322, "snap", T=34, uaf=60, faf=40, sw=60)
    E(k4 + 0.06, "hit", by="A", on="B", v=1.1, dmg=15, limb=("elf", "haf", 0.85), blood=14)
    stop(k4 + 0.06, 0.07)
    B(k4 + 0.08, "hp_x_hurt", -139, "snap")
    E(k4 + 0.08, "flinch", who="B", v=1.0)
    B(k4 + 0.36, "hp_x_guard", -125, "out")
    A(k4 + 0.30, "rt_p_guard", -325, "out")
    # (v2) the cut arm only makes him angrier: thrust, beaten aside
    m1 = k4 + 0.80
    B(m1 - 0.16, "hp_x_thrust_wind", -115, "back")
    B(m1, "hp_x_thrust", -150, "snap")
    E(m1 - 0.04, "thrust", v=0.9)
    A(m1 - 0.08, "rt_p_guard", -340, "io")
    A(m1 - 0.01, "rt_p_parry", -348, "snap")
    E(m1, "clash", v=1.0)
    stop(m1, 0.05)
    A(m1 + 0.12, "rt_p_parry", -360, "out")
    B(m1 + 0.16, "hp_x_guard", -130, "out")
    # he stamps a kick into the aspis and the spartan rocks back
    m2 = m1 + 0.42
    A(m2 - 0.14, "kick_wind", -352, "back", alt=1, grip=0, uaf=130, faf=60, sw=72, uab=200, fab=170)
    A(m2, "rt_kick_p", -322, "snap")
    B(m2 - 0.06, "hp_x_guard", -130, "io", uab=110, fab=60)
    E(m2, "shieldbang", by="A", on="B", v=1.2)
    stop(m2, 0.06)
    B(m2 + 0.04, "hp_x_guard", -93, "snap", T=-14, H=-10, uab=110, fab=60)
    B(m2 + 0.30, "hp_x_guard", -85, "out")
    A(m2 + 0.22, "rt_p_guard", -340, "out")
    # pugio lunge at the belly; the xiphos knocks it wide
    m3 = m2 + 0.55
    A(m3 - 0.14, "rt_p_wind", -352, "back")
    A(m3, "rt_p_slash", -270, "snap")
    E(m3 - 0.04, "swoosh", v=0.8)
    B(m3 - 0.08, "hp_x_guard", -87, "io")
    B(m3 - 0.01, "hp_x_parry", -83, "snap")
    E(m3, "clash", v=1.0)
    stop(m3, 0.05)
    A(m3 + 0.12, "rt_p_slash", -282, "out", T=10)
    # and the return cut opens his chest
    m4 = m3 + 0.30
    B(m4 - 0.12, "hp_x_side_wind", -90, "back")
    B(m4, "hp_x_side", -115, "snap")
    A(m4 - 0.04, "rt_p_guard", -300, "io")
    E(m4, "hit", by="B", on="A", v=1.1, dmg=12, limb=("sho", "hip", 0.35), blood=12)
    stop(m4, 0.07)
    A(m4 + 0.02, "recoil", -330, "snap", alt=1)
    E(m4 + 0.02, "flinch", who="A", v=0.9)
    E(m4 + 0.06, "ooh", v=0.9)
    A(m4 + 0.30, "stagger", -365, "out", alt=1)
    B(m4 + 0.26, "hp_x_side", -115, "out", T=12)
    B(m4 + 0.60, "hp_x_guard", -125, "io")
    A(m4 + 0.60, "rt_p_guard", -325, "io")
    # bleeding, he flies back in: pugio on the xiphos, pugio on the bronze
    m5 = m4 + 0.95
    A(m5 - 0.14, "rt_p_wind", -340, "back")
    A(m5, "rt_p_slash", -290, "snap", sw=70)
    E(m5 - 0.04, "swoosh", v=0.8)
    B(m5 - 0.08, "hp_x_guard", -128, "io")
    B(m5 - 0.01, "hp_x_parry", -126, "snap")
    E(m5, "clash", v=1.0)
    stop(m5, 0.05)
    A(m5 + 0.12, "rt_p_slash", -300, "out", sw=78)
    m6 = m5 + 0.32
    A(m6 - 0.12, "rt_p_wind", -318, "back")
    A(m6, "rt_p_slash", -298, "snap")
    E(m6 - 0.04, "swoosh", v=0.8)
    B(m6 - 0.08, "hp_x_guard", -124, "io")
    B(m6 - 0.02, "hp_x_guard", -122, "snap", uab=110, fab=60, T=-6)
    E(m6, "shieldhit", by="A", on="B", v=1.0)
    stop(m6, 0.05)
    A(m6 + 0.14, "rt_p_slash", -296, "out")
    # the xiphos stabs back; he spins out of it
    m7 = m6 + 0.42
    B(m7 - 0.14, "hp_x_thrust_wind", -118, "back")
    B(m7, "hp_x_thrust", -160, "snap")
    E(m7 - 0.04, "thrust", v=0.9)
    A(m7 - 0.10, "rt_p_guard", -305, "io")
    A(m7 - 0.01, "rt_p_guard", -350, "snap", T=-24, H=-20, sq=0.05)
    E(m7 - 0.02, "swoosh", v=1.0)
    E(m7 + 0.02, "ooh", v=0.8)
    A(m7 + 0.20, "rt_p_guard", -340, "out", T=-8)
    B(m7 + 0.22, "hp_x_thrust", -150, "out", T=14)
    B(m7 + 0.45, "hp_x_guard", -125, "io")
    A(m7 + 0.45, "rt_p_guard", -325, "io")
    k4 = m7 + 0.15
    # 5: the shield bash sends him sprawling, back toward his trident
    k5 = k4 + 0.75
    B(k5 - 0.20, "hp_x_guard", -119, "back", sq=-0.1)
    B(k5, "hp_x_bash", -197, "snap")
    E(k5 - 0.04, "zip", v=0.8)
    A(k5 - 0.10, "rt_p_slash", -318, "io")
    E(k5, "hit", by="B", on="A", part="hab", v=1.3, dmg=0, big=True)
    stop(k5, 0.08)
    A(k5 + 0.02, "recoil", -340, "snap", alt=1)
    A(k5 + 0.30, "tumble", -440, "out", air=50, rot=-150, alt=1)
    A(k5 + 0.56, "fallen", -500, "in", rot=-360, alt=1, nosw=1)
    E(k5 + 0.56, "thud", v=1.0)
    E(k5 + 0.56, "dust", x=-500, v=0.9)
    B(k5 + 0.30, "hp_x_bash", -203, "out", T=14)
    B(k5 + 0.60, "hp_x_guard", -207, "io")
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
    # (v2) trident in both hands now: three fast jabs into the aspis, a cut
    # at the shaft, and the shield shoves him back to the wall of sand
    R = dict(rot=-360)
    r0 = g0 + 0.75
    A(r0, "rt_two", ax + 15, "out", **R)
    B(r0, "hp_x_guard", bx + 50, "io")
    E(r0 - 0.10, "crowd", v=1.0, dur=2.5)
    for i, hi in enumerate((0, 1, 0)):
        tj = g0 + 1.10 + 0.32 * i
        bxj = bx + 50 - 8 * i
        A(tj - 0.14, "rt_two", bxj - 300, "back", T=-6, **R)
        A(tj, "rt_two_jab", bxj - 262, "snap", sw=(80 if hi else 108), **R)
        E(tj - 0.04, "thrust", v=1.0)
        B(tj - 0.10, "hp_x_guard", bxj, "io")
        B(tj - 0.02, "hp_x_shield_hi" if hi else "hp_x_shield_lo", bxj - 2, "snap")
        E(tj, "shieldhit", by="A", on="B", v=1.0 + 0.1 * i)
        stop(tj, 0.05)
        A(tj + 0.15, "rt_two", bxj - 290, "out", **R)
        B(tj + 0.12, "hp_x_shield_hi" if hi else "hp_x_shield_lo", bxj + 6, "out")
    # the spartan steps in and chops at the shaft: steel on steel
    r4 = g0 + 2.20
    B(r4 - 0.18, "hp_x_over_wind", bx + 10, "back")
    B(r4, "hp_x_over", bx - 20, "snap")
    E(r4 - 0.04, "swoosh", v=0.9)
    A(r4 - 0.10, "rt_two", ax + 25, "io", **R)
    A(r4 - 0.01, "rt_two_parry", ax + 20, "snap", **R)
    E(r4, "clash", v=1.2, big=True)
    stop(r4, 0.08)
    A(r4 + 0.14, "rt_two_parry", ax + 5, "out", T=-14, **R)
    B(r4 + 0.16, "hp_x_over", bx - 10, "out", T=14)
    # shield charge: he hops back out of it and crouches, ready to spring
    r5 = r4 + 0.50
    B(r5 - 0.16, "hp_x_guard", bx + 10, "back", sq=-0.1)
    B(r5, "hp_x_bash", bx - 40, "snap")
    E(r5 - 0.04, "zip", v=0.8)
    A(r5 - 0.10, "crouch", ax + 10, "back", sw=90, grip=1, uaf=120, faf=80, sq=-0.12, **R)
    A(r5 + 0.04, "jump_tuck", ax - 30, "out", air=42, sw=90, grip=1, uaf=120, faf=80, **R)
    E(r5 + 0.02, "swoosh", v=0.7)
    A(r5 + 0.24, "crouch", ax - 50, "in", sw=100, grip=1, uaf=60, faf=20, sq=-0.14, **R)
    E(r5 + 0.24, "ground", x=ax - 50, v=0.5)
    A(r5 + 0.55, "crouch", ax + 20, "io", sw=150, grip=1, uaf=20, faf=0, sq=-0.16, **R)
    B(r5 + 0.25, "hp_x_bash", bx - 36, "out", T=12)
    B(r5 + 0.55, "hp_x_guard", bx, "io")
    g0 = r5 + 0.55 - 0.50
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
    E(3.6, "song", name="song_rave", drop=32.06, drop_at=tk, duck_at=tk - 1.3,
      pre=0.34, duck=0.12, post=0.95)
    stop(tk, 0.10)
    bx -= 88
    ax += 100
    A(tk + 0.02, "rt_jab", ax + 4, "io", rot=-360, sw=40, grip=1, T=10, H=-10, headless=1)
    fz = tk + 0.12
    E(fz, "freezeframe", dur=1.2, zoom=0.18, x=bx - 40)
    A(fz + 0.30, "kneel", ax - 60, "out", rot=-360, headless=1, grip=0, nosw=1)
    A(fz + 0.75, "fallen", ax - 115, "in", rot=-360, headless=1, nosw=1)
    E(fz + 0.30, "prop", id="trident2", style=GLAD,
      keys=[(fz + 0.30, "held", "A"), (fz + 0.70, ax - 40, 4, 10)], until=1e9)
    E(fz + 0.75, "thud", v=1.0)
    E(fz + 0.75, "dust", x=ax - 115, v=1.0)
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
