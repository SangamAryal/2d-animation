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
            alt_kind="pugio", alt_blade=34, ghost="#c58a5a", trail="#fff1e0", limb=8.5,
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
pose("rt_guard", T=10, H=4, uaf=120, faf=70, sw=82, grip=0, uab=200, fab=160,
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
pose("hp_guard", T=8, H=2, uaf=70, faf=10, sw=100, grip=0, uab=120, fab=40,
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


def build(drawn=True, look=False):
    T = {"A": Track(facing=1), "B": Track(facing=-1)}
    ev = []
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
        end = 3.6
    return dict(fighters=[("B", T["B"], SPARTAN), ("A", T["A"], GLAD)],
                events=ev, end=end,
                title=(("GLADIATOR", "#b07443"), ("SPARTAN", "#a3161d")),
                springy=True, fluid=True, drawn=drawn, theme="arena", red_hits=True,
                clear_hands=30)
