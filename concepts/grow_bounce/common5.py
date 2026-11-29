import colorsys, json, os
import numpy as np

PRM = json.load(open(os.environ.get("SATISFY_PARAMS", "params.json")))
SEED = int(PRM.get("seed", 1))
KEY = int(PRM.get("key_shift", 0))
W, H, FPS = 1080, 1920, 30
CX, CY = 540.0, 1000.0
R = 450.0                        # inner radius of the arena
RING_W = 9
R0 = float(PRM.get("r0", 24.0))  # starting ball radius
FILL_FRAC = 0.965                # the run ends when the ball reaches this share of R
GRAV = float(PRM.get("gravity", 2600.0))
VMIN = 750.0
T_TARGET = float(PRM.get("target_time", 10.5))
OUTRO = float(PRM.get("outro", 2.0))
HUE0 = float(PRM.get("hue_start", 0.6))
HUE_SPAN = float(PRM.get("hue_span", 0.7))
SAT = float(PRM.get("saturation", 0.65))


def hue_col(frac, sat=None, val=1.0):
    return np.array(colorsys.hsv_to_rgb((HUE0 + HUE_SPAN * frac) % 1.0, SAT if sat is None else sat, val),
                    np.float32)
