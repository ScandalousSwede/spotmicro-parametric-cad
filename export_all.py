"""
SpotMicro Export — Batch export all parts to STL, STEP, and 3MF.
Usage: python export_all.py [--stl] [--step] [--3mf] [--all] [--lx225-only]
"""

import io
import os
import sys

import cadquery as cq

from body import (
    make_chassis_half, make_body_cover_top, make_body_cover_bottom,
    make_front_piece, make_chassis_plate,
)
from shoulder import make_shoulder
from upper_leg import make_upper_leg, make_leg_cover
from lower_leg import make_lower_leg
from foot import make_foot


PARTS = {
    "chassis_left":     lambda: make_chassis_half("left"),
    "chassis_right":    lambda: make_chassis_half("right"),
    "cover_top":        make_body_cover_top,
    "cover_bottom":     make_body_cover_bottom,
    "front_piece":      make_front_piece,
    "chassis_plate":    make_chassis_plate,
    "shoulder_left":    lambda: make_shoulder("left"),
    "shoulder_right":   lambda: make_shoulder("right"),
    "upper_leg_left":   lambda: make_upper_leg("left"),
    "upper_leg_right":  lambda: make_upper_leg("right"),
    "leg_cover_left":   lambda: make_leg_cover("left"),
    "leg_cover_right":  lambda: make_leg_cover("right"),
    "lower_leg_left":   lambda: make_lower_leg("left"),
    "lower_leg_right":  lambda: make_lower_leg("right"),
    "foot":             make_foot,
}


LX225_PARTS = {"shoulder_left", "shoulder_right", "upper_leg_left", "upper_leg_right"}


def _export_3mf(part: cq.Workplane, path: str) -> bool:
    """Export part as 3MF via trimesh. Returns True on success."""
    try:
        import trimesh
        buf = io.BytesIO()
        cq.exporters.export(part, buf, exportType="STL")
        buf.seek(0)
        mesh = trimesh.load(buf, file_type="stl")
        mesh.export(path, file_type="3mf")
        return True
    except ImportError:
        return False
    except Exception as e:
        print(f"(3MF error: {e})", end=" ")
        return False


def export_parts(out_dir: str, fmt: str = "both", lx225_only: bool = False):
    os.makedirs(out_dir, exist_ok=True)
    parts = {k: v for k, v in PARTS.items() if not lx225_only or k in LX225_PARTS}
    trimesh_warned = False

    for name, factory in parts.items():
        print(f"  Generating {name}...", end=" ", flush=True)
        part = factory()
        bb = part.val().BoundingBox()

        if fmt in ("stl", "both", "3mf"):
            stl_path = os.path.join(out_dir, f"{name}.stl")
            cq.exporters.export(part, stl_path, exportType="STL")

        if fmt in ("step", "both"):
            step_path = os.path.join(out_dir, f"{name}.step")
            cq.exporters.export(part, step_path, exportType="STEP")

        if fmt in ("3mf", "both"):
            ok = _export_3mf(part, os.path.join(out_dir, f"{name}.3mf"))
            if not ok and not trimesh_warned:
                print("[trimesh not installed — pip install trimesh to enable 3MF]", end=" ")
                trimesh_warned = True

        print(f"{bb.xlen:.1f} x {bb.ylen:.1f} x {bb.zlen:.1f} mm")

    print(f"\n  Exported {len(parts)} parts to {out_dir}")


if __name__ == "__main__":
    out_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), "outputs")

    fmt = "both"
    if "--stl" in sys.argv:
        fmt = "stl"
    elif "--step" in sys.argv:
        fmt = "step"
    elif "--3mf" in sys.argv:
        fmt = "3mf"

    lx225_only = "--lx225-only" in sys.argv
    label = "LX225 parts only" if lx225_only else f"{len(PARTS)} parts"
    print(f"Exporting {label} ({fmt})...")
    export_parts(out_dir, fmt, lx225_only=lx225_only)
