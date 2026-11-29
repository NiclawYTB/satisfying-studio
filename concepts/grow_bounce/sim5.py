"""A ball bouncing inside a circle that grows a little at every bounce until it fills it.
The growth step is searched so that the circle is full around target_time."""
import pickle
import numpy as np
from common5 import *

DT = 1 / 1200


def simulate(grow, seed, record=False):
    rng = np.random.default_rng(seed)
    p = np.array([rng.uniform(-140, 140), -rng.uniform(150, 260)])
    v = np.array([rng.choice([-1, 1]) * rng.uniform(650, 950), rng.uniform(-200, 100)])
    r, t, step = R0, 0.0, 0
    bounces, path = [], []
    t_fill = None
    while t < 40:
        v[1] += GRAV * DT
        p += v * DT
        t += DT
        step += 1
        d = np.hypot(p[0], p[1])
        if d + r >= R:
            n = p / d
            vn = v @ n
            if vn > 0:
                v = v - 2 * vn * n
                tang = np.array([-n[1], n[0]])
                v += tang * rng.uniform(-0.06, 0.06) * np.hypot(*v)       # tiny nudge: no periodic orbits
                sp = np.hypot(*v)
                if sp < VMIN:
                    v *= VMIN / sp
                r = min(r + grow, R * FILL_FRAC)
                bounces.append((t, float(np.arctan2(n[1], n[0])), r, float(sp)))
                if r >= R * FILL_FRAC - 1e-6:
                    t_fill = t
            p = n * max(0.0, R - r - 0.01)
        if record and step % 4 == 0:
            path.append((t, p[0], p[1], r))
        if t_fill is not None:
            break
    return t_fill, bounces, path


def search(seed):
    lo, hi = 0.3, 60.0
    best = None
    for _ in range(28):
        g = np.sqrt(lo * hi)
        tf, b, _ = simulate(g, seed)
        if tf is None or tf > T_TARGET:
            lo = g
        else:
            hi = g
        if tf is not None and (best is None or abs(tf - T_TARGET) < abs(best[1] - T_TARGET)):
            best = (g, tf)
    return best[0]


if __name__ == "__main__":
    g = search(SEED + 11)
    t_fill, bounces, path = simulate(g, SEED + 11, record=True)
    # coast a little after the fill so the camera can settle (ball frozen, full)
    path.append((t_fill + OUTRO + 1.0, path[-1][1], path[-1][2], R * FILL_FRAC))
    print("grow", round(g, 2), "t_esc", round(t_fill, 2))
    print("count", len(bounces))
    with open("sim5.pkl", "wb") as f:
        pickle.dump(dict(grow=g, t_fill=t_fill, t_end=t_fill + OUTRO, bounces=bounces,
                         path=np.array(path)), f)
