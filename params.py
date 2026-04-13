"""
SpotMicro Parametric Dimensions — SpotMicroScaled v4
All values in millimeters. Edit SCALE or originals to resize consistently.

Source: SpotMicroScaled v4.step (Fusion 360)
        = Brad Prince v1.02 Assembly × 1.25 uniform scale
Ref:    ServoONLY1 — 1:1 servo placed beside robot for size comparison
Verified: CadQuery volume + linear ratio = 1.2500 on all 10 largest parts
"""

# ── Uniform scale factor ────────────────────────────────────────────────────
SCALE = 1.25  # v4 = v1.02 × 1.25 (confirmed exact via STEP comparison)

def _s(orig: float) -> float:
    """Apply uniform scale to an original v1.02 dimension."""
    return round(orig * SCALE, 2)

# ── Servo body (1:1 real-world reference, NOT scaled) ──────────────────────
# LX225 bus servo — replaces MG996R (40.4 × 20.5 × 63.2 mm)
SERVO_LENGTH = 40.00       # X — LX225 body length
SERVO_WIDTH  = 20.00       # Y — LX225 body width
SERVO_HEIGHT = 51.10       # Z — LX225 body height (no protruding horn)

# ── LX225 flange-mount interface (real-world, NOT scaled) ────────────────────
# Source: spotmicro-chatgpt-lx225-mounting-analysis-2026-03-02.md
LX225_BODY_X        = 40.00   # servo body length
LX225_BODY_Y        = 20.00   # servo body width
LX225_BODY_Z        = 51.10   # servo body height
LX225_FLANGE_OD     = 19.50   # output flange outer diameter
LX225_FLANGE_BORE   = 20.00   # recommended bracket bore (0.5 mm clearance)
LX225_FLANGE_DEPTH  =  2.20   # flange seating depth in bracket
LX225_BOLT_PCD      = 14.00   # bolt circle pitch circle diameter
LX225_BOLT_DIA      =  2.70   # M2.5 clearance hole diameter
LX225_BOLT_N        =  4      # number of bolt circle holes
LX225_SHAFT_DIA     =  6.00   # dual-sided output shaft diameter
LX225_SHAFT_RELIEF  =  6.50   # bracket through-hole for shaft (0.5 mm clearance)
LX225_SHAFT_PROTRUDE=  4.00   # shaft protrusion each side
LX225_BODY_PKT_X    = 40.50   # anti-rotation body pocket X (0.5 mm clearance)
LX225_BODY_PKT_Y    = 20.50   # anti-rotation body pocket Y (0.5 mm clearance)
LX225_WIRE_W        = 10.00   # wire exit channel width
LX225_WIRE_H        =  7.00   # wire exit channel height
LX225_MOUNT_SPACING = 13.00   # M3 side-face mounting hole spacing
LX225_MOUNT_OFFSET  =  7.00   # M3 side-face hole offset from edge

# ── Body ─────────────────────────────────────────────────────────────────────
#                           v1.02 original → scaled v4
BODY_COVER_LENGTH  = _s(114.0)   # 142.50  — top/bottom body shells X
BODY_COVER_WIDTH   = _s(180.0)   # 225.00  — full shoulder-to-shoulder Y
BODY_COVER_TOP_H   = _s( 42.5)   #  53.12  — top cover Z
BODY_COVER_BOT_H   = _s( 42.4)   #  53.00  — bottom cover Z

CHASSIS_HALF_LEN   = _s(110.0)   # 137.50  — left/right chassis frame X
CHASSIS_HALF_WIDTH = _s( 52.5)   #  65.63  — single chassis half Y
CHASSIS_HEIGHT     = _s( 70.0)   #  87.50  — full chassis Z

FRONT_PIECE_LEN    = _s(114.0)   # 142.50  — nose/front bracket X
FRONT_PIECE_WIDTH  = _s( 69.8)   #  87.25  — Y
FRONT_PIECE_HEIGHT = _s( 70.0)   #  87.50  — Z

CHASSIS_PLATE_LEN  = _s(106.0)   # 132.50  — electronics plate X
CHASSIS_PLATE_WIDTH= _s(124.0)   # 155.00  — Y
CHASSIS_PLATE_THICK= _s(  5.4)   #   6.75  — Z

# ── Shoulder ─────────────────────────────────────────────────────────────────
SHOULDER_LENGTH    = _s( 37.5)   #  46.88  — shoulder bracket X
SHOULDER_WIDTH     = _s( 46.0)   #  57.50  — Y
SHOULDER_HEIGHT    = _s( 56.5)   #  70.63  — Z

# ── Upper Leg ────────────────────────────────────────────────────────────────
UPPER_LEG_WIDTH    = _s( 39.8)   #  49.75  — upper arm link X
UPPER_LEG_DEPTH    = _s(115.5)   # 144.38  — Y (includes servo pocket)
UPPER_LEG_LENGTH   = _s(104.9)   # 131.12  — Z functional segment

LEG_COVER_WIDTH    = _s( 45.9)   #  57.38  — arm cover X
LEG_COVER_DEPTH    = _s(117.1)   # 146.38  — Y
LEG_COVER_LENGTH   = _s(107.0)   # 133.75  — Z

# ── Lower Leg ────────────────────────────────────────────────────────────────
LOWER_LEG_WIDTH    = _s( 36.9)   #  46.12  — X
LOWER_LEG_DEPTH    = _s(124.0)   # 155.00  — Y
LOWER_LEG_LENGTH   = _s(107.4)   # 134.25  — Z functional segment

# ── Foot / Toe ───────────────────────────────────────────────────────────────
FOOT_WIDTH         = _s( 20.0)   #  25.00  — X
FOOT_DEPTH         = _s( 34.7)   #  43.38  — Y
FOOT_HEIGHT        = _s( 27.0)   #  33.75  — Z

# ── Derived / Assembly ───────────────────────────────────────────────────────
# Original v1.02 overall bounding box: 251.2 x 363.9 x 210.4 mm
ROBOT_TOTAL_X      = _s(251.2)   # 314.0
ROBOT_TOTAL_Y      = _s(363.9)   # 454.9
ROBOT_TOTAL_Z      = _s(210.4)   # 263.0

# ── Wall thickness defaults (real-world, not scaled) ─────────────────────────
WALL_THICK         =   3.0    # 3mm wall for FDM printing
FILLET_R           =   1.5    # default fillet radius

# ── Screw/fastener (real-world, not scaled) ──────────────────────────────────
M3_HOLE_DIA        =   3.2    # M3 clearance hole
M3_NUT_WIDTH       =   5.5    # M3 captive nut pocket width
M3_NUT_THICK       =   2.4
M4_HOLE_DIA        =   4.2    # M4 clearance hole

# ── Bearing (real-world, not scaled) ─────────────────────────────────────────
BEARING_OD         =  16.0    # 625ZZ outer diameter
BEARING_ID         =   5.0    # 625ZZ inner diameter
BEARING_WIDTH      =   5.0    # 625ZZ width
