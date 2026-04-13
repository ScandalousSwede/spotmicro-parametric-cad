# SpotMicro Parametric CAD — Parametric Robot Design for Sim-to-Real Transfer

Fully parametric [CadQuery](https://github.com/CadQuery/cadquery) model of the SpotMicro quadruped robot, designed for rapid iteration between simulation environments and physical hardware. Every dimension flows from a single parameter file, making it straightforward to rescale the robot, swap servo models, or generate URDF-compatible link geometries for sim-to-real transfer pipelines.

## Overview

This project reimplements the SpotMicro mechanical design as parametric Python scripts rather than static CAD files. The geometry is derived from the Brad Prince v1.02 assembly with a verified 1.25× uniform scale, and all parts are built programmatically using CadQuery's constructive solid geometry API.

**Why parametric?** Traditional CAD workflows produce fixed geometry that's difficult to adapt for simulation. A parametric approach means:

- **One parameter change** propagates to every affected part automatically
- **Batch export** generates print-ready STL, STEP, and 3MF in a single command
- **URDF-compatible dimensions** are defined in the same parameter file used for CAD generation, eliminating drift between simulation and hardware models
- **Servo interface geometry** (flange bore, bolt circle, body pocket, wire channels) is parametrically defined for the LX-225 bus servo, easily adaptable to other actuators

## Features

- **Central parameter file** (`params.py`) — all dimensions, scale factors, servo specs, fastener sizes, and bearing dimensions in one place
- **7 parametric part modules** — body (chassis, covers, front piece, plate), shoulder brackets, upper leg links, lower leg links, and foot
- **Full assembly positioning** (`assembly.py`) — places all parts in standing pose with URDF-derived offsets
- **Batch export** (`export_all.py`) — STL, STEP, and 3MF output with bounding box validation
- **LX-225 servo integration** — flange bore, M2.5 bolt circle (14mm PCD), shaft relief, anti-rotation body pocket, and wire routing channels
- **625ZZ bearing seats** — press-fit pockets at all pivot joints
- **Left/right mirroring** — single definition per part, automatic mirroring for opposite side

## Architecture

```
spotmicro-cad/
├── params.py          # Central parameters — edit dimensions here
├── body.py            # Chassis halves, top/bottom covers, front piece, electronics plate
├── shoulder.py        # Shoulder brackets with LX-225 servo mount + bearing seat
├── upper_leg.py       # Upper leg C-channel + snap-on cover, servo mount + pivot holes
├── lower_leg.py       # Lower leg C-channel with weight-reduction slots
├── foot.py            # Rounded foot with ankle pivot
├── assembly.py        # Full robot assembly with URDF-derived positioning
├── export_all.py      # Batch export to STL / STEP / 3MF
└── outputs/           # Generated mesh files (git-ignored)
```

### Part Hierarchy

```
Body (chassis_left/right, cover_top/bottom, front_piece, chassis_plate)
 └── Shoulder (×4) — servo flange mount + bearing seat
      └── Upper Leg (×4) — servo mount + knee/shoulder pivots
           └── Lower Leg (×4) — knee/ankle pivots + lightening slots
                └── Foot (×4) — rounded contact surface
```

### Scaling System

All scaled dimensions pass through `_s(original)` in `params.py`, applying a single `SCALE` factor (default 1.25×) to the v1.02 originals. Real-world constants (servo dims, fasteners, bearings) remain unscaled. To resize the robot, change `SCALE` and re-export.

## Usage

### Requirements

- Python 3.10+
- CadQuery 2.x (`pip install cadquery`)
- Optional: [CQ-editor](https://github.com/CadQuery/CQ-editor) for interactive viewing
- Optional: [trimesh](https://trimsh.org) for 3MF export

### Export All Parts

```bash
python export_all.py              # STL + STEP (default)
python export_all.py --stl        # STL only
python export_all.py --step       # STEP only
python export_all.py --3mf        # STL + 3MF (requires trimesh)
python export_all.py --lx225-only # Only servo-mount parts (shoulders + upper legs)
```

### View Assembly

```bash
python assembly.py    # Builds full robot, exports STEP to outputs/
```

### Modify Dimensions

Edit `params.py` → change `SCALE`, servo parameters, wall thickness, or any individual dimension → re-run export. All dependent geometry updates automatically.

## Reference Dimensions

| Part | v1.02 Original (mm) | v4 Scaled (mm) | Axes |
|------|---------------------|-----------------|------|
| Body cover | 114 × 180 × 42.5 | 142.5 × 225.0 × 53.1 | L×W×H |
| Chassis half | 110 × 52.5 × 70 | 137.5 × 65.6 × 87.5 | L×W×H |
| Front piece | 114 × 69.8 × 70 | 142.5 × 87.3 × 87.5 | L×W×H |
| Chassis plate | 106 × 124 × 5.4 | 132.5 × 155.0 × 6.8 | L×W×T |
| Shoulder | 37.5 × 46 × 56.5 | 46.9 × 57.5 × 70.6 | L×W×H |
| Upper leg | 39.8 × 115.5 × 104.9 | 49.8 × 144.4 × 131.1 | W×D×L |
| Lower leg | 36.9 × 124 × 107.4 | 46.1 × 155.0 × 134.2 | W×D×L |
| Foot | 20 × 34.7 × 27 | 25.0 × 43.4 × 33.7 | W×D×H |
| **Robot total** | **251 × 364 × 210** | **314 × 455 × 263** | X×Y×Z |

## Future Work

- **URDF/XACRO export** — auto-generate URDF from `params.py` with matching link dimensions, joint limits, and inertial properties
- **Gazebo / MuJoCo simulation** — validated sim models with collision meshes derived from the same parametric source
- **ROS 2 integration** — `robot_description` package with launch files for visualization (`rviz2`) and simulation
- **Inverse kinematics** — analytical IK solver using the parametric link lengths
- **Multi-configuration support** — define robot variants (mini, standard, large) as parameter presets
- **FEA-informed wall thickness** — parametric stress analysis for print optimization

## License

MIT License — see [LICENSE](LICENSE) for details.

## Author

**Ethan Gillese** — University of Alberta
