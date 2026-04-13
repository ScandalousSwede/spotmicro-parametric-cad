"""
SpotMicro Foot / Toe Cap — Parametric CadQuery model (Scaled v4)
Generates foot with rubber toe contact surface.
"""

import cadquery as cq
from params import (
    FOOT_WIDTH, FOOT_DEPTH, FOOT_HEIGHT,
    WALL_THICK, FILLET_R, BEARING_ID,
)


def make_foot():
    """
    Foot — 25.0 x 43.4 x 33.7 mm
    Rounded bottom for ground contact, pivot hole at top.
    """
    W, D, H = FOOT_WIDTH, FOOT_DEPTH, FOOT_HEIGHT
    wt = WALL_THICK
    toe_r = W / 2  # hemispherical toe

    # Main body
    foot = (
        cq.Workplane("XY")
        .box(W, D, H)
        .edges("|Z").fillet(FILLET_R)
        .edges("<Z").fillet(toe_r * 0.8)  # rounded bottom
    )

    # Hollow out to save material
    foot = foot.shell(-wt)

    # Ankle pivot hole (top, through Y-axis)
    foot = (
        foot
        .faces(">Z").workplane(offset=-wt - 3)
        .transformed(rotate=(90, 0, 0))
        .circle(BEARING_ID / 2)
        .cutThruAll()
    )

    return foot


if __name__ == "__main__":
    part = make_foot()
    bb = part.val().BoundingBox()
    print(f"foot: {bb.xlen:.1f} x {bb.ylen:.1f} x {bb.zlen:.1f} mm")
