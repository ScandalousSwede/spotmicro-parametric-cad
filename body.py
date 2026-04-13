"""
SpotMicro Body — Parametric CadQuery model (Scaled v4 dimensions)
Generates: chassis halves, top/bottom covers, front piece, chassis plate.
"""

import cadquery as cq
from params import (
    BODY_COVER_LENGTH, BODY_COVER_WIDTH, BODY_COVER_TOP_H, BODY_COVER_BOT_H,
    CHASSIS_HALF_LEN, CHASSIS_HALF_WIDTH, CHASSIS_HEIGHT,
    FRONT_PIECE_LEN, FRONT_PIECE_WIDTH, FRONT_PIECE_HEIGHT,
    CHASSIS_PLATE_LEN, CHASSIS_PLATE_WIDTH, CHASSIS_PLATE_THICK,
    WALL_THICK, FILLET_R, M3_HOLE_DIA,
)


def make_chassis_half(side: str = "left"):
    """
    Chassis frame half — 137.5 x 65.6 x 87.5 mm
    Hollow box with servo mounting bosses and screw holes.
    side: 'left' or 'right' (mirrored)
    """
    L, W, H = CHASSIS_HALF_LEN, CHASSIS_HALF_WIDTH, CHASSIS_HEIGHT
    wt = WALL_THICK

    shell = (
        cq.Workplane("XY")
        .box(L, W, H)
        .edges("|Z").fillet(FILLET_R)
        .shell(-wt)
    )

    # Servo mounting holes (2 per side, vertical through top face)
    servo_spacing = L * 0.5
    shell = (
        shell
        .faces(">Z").workplane()
        .pushPoints([(-servo_spacing / 2, 0), (servo_spacing / 2, 0)])
        .hole(M3_HOLE_DIA, wt + 1)
    )

    # Chassis-to-chassis bolt holes (3 holes along inner face)
    bolt_spacing = L / 4
    shell = (
        shell
        .faces(">Y" if side == "left" else "<Y").workplane()
        .pushPoints([(-bolt_spacing, 0), (0, 0), (bolt_spacing, 0)])
        .hole(M3_HOLE_DIA, wt + 1)
    )

    if side == "right":
        shell = shell.mirror("YZ")

    return shell


def make_body_cover_top():
    """Top body shell — 142.5 x 225.0 x 53.1 mm (open bottom)"""
    L, W, H = BODY_COVER_LENGTH, BODY_COVER_WIDTH, BODY_COVER_TOP_H
    wt = WALL_THICK

    # Outer box
    outer = cq.Workplane("XY").box(L, W, H).edges("|Z").fillet(FILLET_R)
    # Inner cutout (open bottom: shift inner down so bottom face is flush)
    inner = cq.Workplane("XY").box(
        L - 2 * wt, W - 2 * wt, H
    ).translate((0, 0, -wt / 2))
    cover = outer.cut(inner)

    # Screw holes along perimeter
    holes = []
    for i in range(4):
        y = -W / 2 + 15 + i * (W - 30) / 3
        holes.extend([(L / 2 - 6, y), (-L / 2 + 6, y)])
    for i in range(2):
        x = -L / 2 + 25 + i * (L - 50)
        holes.extend([(x, W / 2 - 6), (x, -W / 2 + 6)])

    cover = (
        cover
        .faces(">Z").workplane()
        .pushPoints(holes)
        .hole(M3_HOLE_DIA, wt + 1)
    )

    return cover


def make_body_cover_bottom():
    """Bottom body shell — 142.5 x 225.0 x 53.0 mm (open top)"""
    L, W, H = BODY_COVER_LENGTH, BODY_COVER_WIDTH, BODY_COVER_BOT_H
    wt = WALL_THICK

    # Outer box
    outer = cq.Workplane("XY").box(L, W, H).edges("|Z").fillet(FILLET_R)
    # Inner cutout (open top: shift inner up so top face is flush)
    inner = cq.Workplane("XY").box(
        L - 2 * wt, W - 2 * wt, H
    ).translate((0, 0, wt / 2))
    cover = outer.cut(inner)

    # Matching screw holes
    holes = []
    for i in range(4):
        y = -W / 2 + 15 + i * (W - 30) / 3
        holes.extend([(L / 2 - 6, y), (-L / 2 + 6, y)])
    for i in range(2):
        x = -L / 2 + 25 + i * (L - 50)
        holes.extend([(x, W / 2 - 6), (x, -W / 2 + 6)])

    cover = (
        cover
        .faces("<Z").workplane()
        .pushPoints(holes)
        .hole(M3_HOLE_DIA, wt + 1)
    )

    return cover


def make_front_piece():
    """Front nose bracket — 142.5 x 87.3 x 87.5 mm"""
    L, W, H = FRONT_PIECE_LEN, FRONT_PIECE_WIDTH, FRONT_PIECE_HEIGHT
    wt = WALL_THICK

    # Outer box
    outer = cq.Workplane("XY").box(L, W, H).edges("|Z").fillet(FILLET_R)
    # Inner cutout (hollow, open on rear face +Y)
    inner = cq.Workplane("XY").box(
        L - 2 * wt, W, H - 2 * wt
    ).translate((0, wt / 2, 0))
    nose = outer.cut(inner)

    # Ultrasonic sensor cutout (front face -Y, centered)
    sensor_w, sensor_h = 25.0, 15.0
    nose = (
        nose
        .faces("<Y").workplane()
        .rect(sensor_w, sensor_h)
        .cutThruAll()
    )

    return nose


def make_chassis_plate():
    """Electronics mounting plate — 132.5 x 155.0 x 6.8 mm"""
    L, W, T = CHASSIS_PLATE_LEN, CHASSIS_PLATE_WIDTH, CHASSIS_PLATE_THICK

    plate = (
        cq.Workplane("XY")
        .box(L, W, T)
        .edges("|Z").fillet(FILLET_R)
    )

    # Corner mounting holes
    inset = 8.0
    corners = [
        ( L / 2 - inset,  W / 2 - inset),
        (-L / 2 + inset,  W / 2 - inset),
        ( L / 2 - inset, -W / 2 + inset),
        (-L / 2 + inset, -W / 2 + inset),
    ]
    plate = (
        plate
        .faces(">Z").workplane()
        .pushPoints(corners)
        .hole(M3_HOLE_DIA, T)
    )

    # RPi / Jetson mounting holes (generic 58x49mm pattern)
    rpi_holes = [
        (-29, -24.5), (29, -24.5), (-29, 24.5), (29, 24.5)
    ]
    plate = (
        plate
        .faces(">Z").workplane()
        .pushPoints(rpi_holes)
        .hole(2.7, T)  # M2.5 for RPi
    )

    return plate


if __name__ == "__main__":
    # Quick validation — export all body parts
    for name, part_fn in [
        ("chassis_left", lambda: make_chassis_half("left")),
        ("chassis_right", lambda: make_chassis_half("right")),
        ("cover_top", make_body_cover_top),
        ("cover_bottom", make_body_cover_bottom),
        ("front_piece", make_front_piece),
        ("chassis_plate", make_chassis_plate),
    ]:
        part = part_fn()
        bb = part.val().BoundingBox()
        print(f"{name}: {bb.xlen:.1f} x {bb.ylen:.1f} x {bb.zlen:.1f} mm")
