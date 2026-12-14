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
    raise NotImplementedError
