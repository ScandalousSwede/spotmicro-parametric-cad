"""
SpotMicro Lower Leg — Parametric CadQuery model (Scaled v4)
Generates left and right lower leg links with knee pivot and ankle pivot holes.
"""

import cadquery as cq
from params import (
    LOWER_LEG_WIDTH, LOWER_LEG_DEPTH, LOWER_LEG_LENGTH,
    WALL_THICK, FILLET_R, M3_HOLE_DIA, BEARING_ID,
)


def make_lower_leg(side: str = "left"):
    """
    Lower leg link — 46.1 x 155.0 x 134.2 mm
    Tapered C-channel connecting knee to ankle.
    """
    W, D, L = LOWER_LEG_WIDTH, LOWER_LEG_DEPTH, LOWER_LEG_LENGTH
    wt = WALL_THICK

    # Main structural C-channel
    leg = (
        cq.Workplane("XZ")
        .rect(W, L)
        .extrude(D)
        .translate((0, -D / 2, 0))
        .edges("|Y").fillet(FILLET_R)
        .shell(-wt)
    )

    # Knee pivot hole (top, through Y-axis)
    leg = (
        leg
        .faces(">Z").workplane(offset=-wt - 5)
        .transformed(rotate=(90, 0, 0))
        .circle(BEARING_ID / 2)
        .cutThruAll()
    )

    # Ankle pivot hole (bottom, through Y-axis)
    leg = (
        leg
        .faces("<Z").workplane(offset=-wt - 5)
        .transformed(rotate=(90, 0, 0))
        .circle(BEARING_ID / 2)
        .cutThruAll()
    )

    # Cross-brace slots (2 rectangular cutouts for weight reduction)
    slot_w = W - 2 * wt - 4
    slot_h = L / 5
    for z_offset in [-L / 5, L / 5]:
        leg = (
            leg
            .faces(">Y").workplane()
            .pushPoints([(0, z_offset)])
            .rect(slot_w, slot_h)
            .cutThruAll()
        )

    if side == "right":
        leg = leg.mirror("XZ")

    return leg


if __name__ == "__main__":
    for side in ["left", "right"]:
        part = make_lower_leg(side)
        bb = part.val().BoundingBox()
        print(f"lower_leg_{side}: {bb.xlen:.1f} x {bb.ylen:.1f} x {bb.zlen:.1f} mm")
