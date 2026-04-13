"""
SpotMicro Assembly — Positions all parts into a complete robot.
Exports a combined STEP file for visualization.
"""

import cadquery as cq
from params import (
    CHASSIS_HALF_WIDTH, CHASSIS_HEIGHT, BODY_COVER_TOP_H, BODY_COVER_BOT_H,
    SHOULDER_LENGTH, SHOULDER_WIDTH, SHOULDER_HEIGHT,
    UPPER_LEG_LENGTH, LOWER_LEG_LENGTH, FOOT_HEIGHT,
    SCALE,
)
from body import (
    make_chassis_half, make_body_cover_top, make_body_cover_bottom,
    make_front_piece, make_chassis_plate,
)
from shoulder import make_shoulder
from upper_leg import make_upper_leg, make_leg_cover
from lower_leg import make_lower_leg
from foot import make_foot


def build_assembly() -> cq.Assembly:
    """
    Build full SpotMicro assembly with all parts positioned.
    Standing pose (legs straight down).
    """
    assy = cq.Assembly(name="SpotMicro_v4_scaled")

    # ── Body center ──────────────────────────────────────────────────────────
    body_z = UPPER_LEG_LENGTH + LOWER_LEG_LENGTH + FOOT_HEIGHT

    # Chassis halves (left and right, separated by gap)
    gap = 2.0  # assembly clearance
    assy.add(
        make_chassis_half("left"),
        name="chassis_left",
        loc=cq.Location((0, -CHASSIS_HALF_WIDTH / 2 - gap / 2, body_z)),
        color=cq.Color(0.1, 0.1, 0.1),
    )
    assy.add(
        make_chassis_half("right"),
        name="chassis_right",
        loc=cq.Location((0, CHASSIS_HALF_WIDTH / 2 + gap / 2, body_z)),
        color=cq.Color(0.1, 0.1, 0.1),
    )

    # Body covers
    assy.add(
        make_body_cover_top(),
        name="cover_top",
        loc=cq.Location((0, 0, body_z + CHASSIS_HEIGHT / 2 + BODY_COVER_TOP_H / 2)),
        color=cq.Color(0.92, 0.83, 0.0),
    )
    assy.add(
        make_body_cover_bottom(),
        name="cover_bottom",
        loc=cq.Location((0, 0, body_z - CHASSIS_HEIGHT / 2 - BODY_COVER_BOT_H / 2)),
        color=cq.Color(0.92, 0.83, 0.0),
    )

    # Front piece
    front_y = -SCALE * 145  # approximate front offset
    assy.add(
        make_front_piece(),
        name="front_piece",
        loc=cq.Location((0, front_y, body_z)),
        color=cq.Color(0.92, 0.83, 0.0),
    )

    # Chassis plate
    assy.add(
        make_chassis_plate(),
        name="chassis_plate",
        loc=cq.Location((0, 0, body_z)),
        color=cq.Color(0.6, 0.6, 0.6),
    )

    # ── Legs (4x: front-left, front-right, rear-left, rear-right) ────────
    # Offsets from body center to shoulder joints
    shoulder_x_offset = SCALE * 93    # shiftx from URDF
    shoulder_y_offset = SCALE * 36    # shifty from URDF
    shoulder_lateral  = SCALE * 52    # shift (lateral from shoulder to leg)

    leg_positions = {
        "front_left":  (-shoulder_x_offset, -shoulder_y_offset, "left"),
        "front_right": (-shoulder_x_offset,  shoulder_y_offset, "right"),
        "rear_left":   ( shoulder_x_offset, -shoulder_y_offset, "left"),
        "rear_right":  ( shoulder_x_offset,  shoulder_y_offset, "right"),
    }

    for leg_name, (sx, sy, side) in leg_positions.items():
        shoulder_z = body_z
        leg_z = shoulder_z - UPPER_LEG_LENGTH / 2
        lower_z = shoulder_z - UPPER_LEG_LENGTH - LOWER_LEG_LENGTH / 2
        foot_z = shoulder_z - UPPER_LEG_LENGTH - LOWER_LEG_LENGTH - FOOT_HEIGHT / 2

        lateral = -shoulder_lateral if side == "left" else shoulder_lateral

        # Shoulder
        assy.add(
            make_shoulder(side),
            name=f"shoulder_{leg_name}",
            loc=cq.Location((lateral + sx, sy, shoulder_z)),
            color=cq.Color(0.1, 0.1, 0.1),
        )

        # Upper leg
        assy.add(
            make_upper_leg(side),
            name=f"upper_leg_{leg_name}",
            loc=cq.Location((lateral + sx, sy, leg_z)),
            color=cq.Color(0.1, 0.1, 0.1),
        )

        # Lower leg
        assy.add(
            make_lower_leg(side),
            name=f"lower_leg_{leg_name}",
            loc=cq.Location((lateral + sx, sy, lower_z)),
            color=cq.Color(0.92, 0.83, 0.0),
        )

        # Foot
        assy.add(
            make_foot(),
            name=f"foot_{leg_name}",
            loc=cq.Location((lateral + sx, sy, foot_z)),
            color=cq.Color(0.6, 0.6, 0.6),
        )

    return assy


if __name__ == "__main__":
    import os
    out_dir = os.path.join(os.path.dirname(__file__), "outputs")
    os.makedirs(out_dir, exist_ok=True)

    print("Building assembly...")
    assy = build_assembly()

    step_path = os.path.join(out_dir, "SpotMicro_v4_assembly.step")
    assy.save(step_path)
    print(f"Saved: {step_path}")
