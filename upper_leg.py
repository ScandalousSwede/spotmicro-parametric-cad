"""
SpotMicro Upper Leg (Arm) — Parametric CadQuery model (Scaled v4)
Generates left and right upper leg links with servo pocket and pivot holes.
"""

import math
import cadquery as cq
from params import (
    UPPER_LEG_WIDTH, UPPER_LEG_DEPTH, UPPER_LEG_LENGTH,
    LEG_COVER_WIDTH, LEG_COVER_DEPTH, LEG_COVER_LENGTH,
    WALL_THICK, FILLET_R, M3_HOLE_DIA, BEARING_OD, BEARING_ID, BEARING_WIDTH,
    LX225_FLANGE_BORE, LX225_FLANGE_DEPTH,
    LX225_BOLT_PCD, LX225_BOLT_DIA, LX225_BOLT_N,
    LX225_SHAFT_RELIEF,
    LX225_BODY_PKT_X, LX225_BODY_PKT_Y,
    LX225_WIRE_W, LX225_WIRE_H,
)


def make_upper_leg(side: str = "left"):
    """
    Upper leg link — 49.8 x 144.4 x 131.1 mm
    Two parallel plates connected by cross-members, with servo pocket.
    side: 'left' or 'right' (mirrored)
    """
    W, D, L = UPPER_LEG_WIDTH, UPPER_LEG_DEPTH, UPPER_LEG_LENGTH
    wt = WALL_THICK

    # Main structural C-channel (open on one side for cover)
    arm = (
        cq.Workplane("XZ")
        .rect(W, L)
        .extrude(D)
        .translate((0, -D / 2, 0))
        .edges("|Y").fillet(FILLET_R)
        .shell(-wt)
    )

    # ── LX225 flange bore (centered on top face) ────────────────────────
    arm = (
        arm
        .faces(">Z").workplane()
        .circle(LX225_FLANGE_BORE / 2)
        .cutBlind(-LX225_FLANGE_DEPTH)
    )

    # ── Bolt circle: 4× M2.5 clearance holes on 14 mm PCD ─────────────────
    angle_step = 360.0 / LX225_BOLT_N
    bolt_pts = [
        (
            (LX225_BOLT_PCD / 2) * math.cos(math.radians(45 + i * angle_step)),
            (LX225_BOLT_PCD / 2) * math.sin(math.radians(45 + i * angle_step)),
        )
        for i in range(LX225_BOLT_N)
    ]
    arm = (
        arm
        .faces(">Z").workplane()
        .pushPoints(bolt_pts)
        .hole(LX225_BOLT_DIA, wt + LX225_FLANGE_DEPTH + 1)
    )

    # ── Shaft relief through-hole (6.5 mm) coaxial with flange bore ─────────
    arm = (
        arm
        .faces(">Z").workplane()
        .circle(LX225_SHAFT_RELIEF / 2)
        .cutThruAll()
    )

    # ── Anti-rotation body pocket (shallow rectangular relief) ──────────────
    body_pocket_depth = 4.0
    arm = (
        arm
        .faces(">Z").workplane(offset=-LX225_FLANGE_DEPTH)
        .rect(LX225_BODY_PKT_X, LX225_BODY_PKT_Y)
        .cutBlind(-body_pocket_depth)
    )

    # ── Wire channel (short face, near connector exit) ─────────────────────
    arm = (
        arm
        .faces("<X").workplane()
        .center(0, L / 2 - wt - LX225_WIRE_H / 2)
        .rect(LX225_WIRE_W, LX225_WIRE_H)
        .cutThruAll()
    )

    # Shoulder pivot hole (top, through Y-axis)
    arm = (
        arm
        .faces(">Z").workplane(offset=-wt - 5)
        .transformed(rotate=(90, 0, 0))
        .circle(BEARING_ID / 2)
        .cutThruAll()
    )

    # Knee pivot hole (bottom, through Y-axis)
    arm = (
        arm
        .faces("<Z").workplane(offset=-wt - 5)
        .transformed(rotate=(90, 0, 0))
        .circle(BEARING_ID / 2)
        .cutThruAll()
    )

    if side == "right":
        arm = arm.mirror("XZ")

    return arm


def make_leg_cover(side: str = "left"):
    """
    Leg cover — 57.4 x 146.3 x 133.8 mm
    Snap-on cover for the upper leg C-channel.
    """
    W, D, L = LEG_COVER_WIDTH, LEG_COVER_DEPTH, LEG_COVER_LENGTH
    wt = WALL_THICK

    cover = (
        cq.Workplane("XZ")
        .rect(W, L)
        .extrude(wt)
        .translate((0, -wt / 2, 0))
        .edges("|Y").fillet(FILLET_R)
    )

    # Snap tabs (4 small bumps on inner face)
    tab_w, tab_h, tab_d = 8.0, 3.0, 1.5
    for z_pos in [-L / 4, L / 4]:
        for x_pos in [-W / 4, W / 4]:
            cover = (
                cover
                .faces("<Y").workplane()
                .pushPoints([(x_pos, z_pos)])
                .rect(tab_w, tab_h)
                .extrude(tab_d)
            )

    if side == "right":
        cover = cover.mirror("XZ")

    return cover


if __name__ == "__main__":
    for side in ["left", "right"]:
        arm = make_upper_leg(side)
        bb = arm.val().BoundingBox()
        print(f"upper_leg_{side}: {bb.xlen:.1f} x {bb.ylen:.1f} x {bb.zlen:.1f} mm")

        cover = make_leg_cover(side)
        bb = cover.val().BoundingBox()
        print(f"leg_cover_{side}: {bb.xlen:.1f} x {bb.ylen:.1f} x {bb.zlen:.1f} mm")
