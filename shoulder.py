"""
SpotMicro Shoulder Bracket — Parametric CadQuery model (Scaled v4)
Generates left and right shoulder mounts with servo pocket and bearing seat.
"""

import math
import cadquery as cq
from params import (
    SHOULDER_LENGTH, SHOULDER_WIDTH, SHOULDER_HEIGHT,
    WALL_THICK, FILLET_R, M3_HOLE_DIA, BEARING_OD, BEARING_ID, BEARING_WIDTH,
    LX225_FLANGE_BORE, LX225_FLANGE_DEPTH,
    LX225_BOLT_PCD, LX225_BOLT_DIA, LX225_BOLT_N,
    LX225_SHAFT_RELIEF,
    LX225_BODY_PKT_X, LX225_BODY_PKT_Y,
    LX225_WIRE_W, LX225_WIRE_H,
)


def make_shoulder(side: str = "left"):
    """
    Shoulder bracket — 46.9 x 57.5 x 70.6 mm
    Contains servo pocket, bearing seat, and mounting bolt holes.
    side: 'left' or 'right' (mirrored)
    """
    L, W, H = SHOULDER_LENGTH, SHOULDER_WIDTH, SHOULDER_HEIGHT
    wt = WALL_THICK

    # Outer shell
    bracket = (
        cq.Workplane("XY")
        .box(L, W, H)
        .edges("|Z").fillet(FILLET_R)
        .shell(-wt)
    )

    # ── LX225 flange bore (centered on top face, captures output flange) ──────
    bracket = (
        bracket
        .faces(">Z").workplane()
        .circle(LX225_FLANGE_BORE / 2)
        .cutBlind(-LX225_FLANGE_DEPTH)
    )

    # ── Bolt circle: 4× M2.5 clearance holes on 14 mm PCD ───────────────────
    angle_step = 360.0 / LX225_BOLT_N
    bolt_pts = [
        (
            (LX225_BOLT_PCD / 2) * math.cos(math.radians(45 + i * angle_step)),
            (LX225_BOLT_PCD / 2) * math.sin(math.radians(45 + i * angle_step)),
        )
        for i in range(LX225_BOLT_N)
    ]
    bracket = (
        bracket
        .faces(">Z").workplane()
        .pushPoints(bolt_pts)
        .hole(LX225_BOLT_DIA, wt + LX225_FLANGE_DEPTH + 1)
    )

    # ── Shaft relief through-holes (6.5 mm) coaxial with flange bore ─────────
    bracket = (
        bracket
        .faces(">Z").workplane()
        .circle(LX225_SHAFT_RELIEF / 2)
        .cutThruAll()
    )

    # ── Anti-rotation body pocket (shallow rectangular relief, top face) ─────
    body_pocket_depth = 4.0
    bracket = (
        bracket
        .faces(">Z").workplane(offset=-LX225_FLANGE_DEPTH)
        .rect(LX225_BODY_PKT_X, LX225_BODY_PKT_Y)
        .cutBlind(-body_pocket_depth)
    )

    # ── Wire channel (short face, bottom of pocket) ───────────────────────────
    bracket = (
        bracket
        .faces("<X").workplane()
        .center(0, -H / 2 + wt + LX225_WIRE_H / 2)
        .rect(LX225_WIRE_W, LX225_WIRE_H)
        .cutThruAll()
    )

    # Bearing seat on outer face (for shoulder joint axle)
    bracket = (
        bracket
        .faces(">Y" if side == "left" else "<Y").workplane()
        .circle(BEARING_OD / 2)
        .cutBlind(-BEARING_WIDTH)
    )

    # Axle through-hole
    bracket = (
        bracket
        .faces(">Y" if side == "left" else "<Y").workplane()
        .circle(BEARING_ID / 2)
        .cutThruAll()
    )

    # Chassis mounting holes (3 holes, top face)
    mount_spacing = L * 0.6
    bracket = (
        bracket
        .faces(">Z").workplane()
        .pushPoints([(-mount_spacing / 2, 0), (0, 0), (mount_spacing / 2, 0)])
        .hole(M3_HOLE_DIA, wt + 1)
    )

    if side == "right":
        bracket = bracket.mirror("XZ")

    return bracket


if __name__ == "__main__":
    for side in ["left", "right"]:
        part = make_shoulder(side)
        bb = part.val().BoundingBox()
        print(f"shoulder_{side}: {bb.xlen:.1f} x {bb.ylen:.1f} x {bb.zlen:.1f} mm")
