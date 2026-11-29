"""Renderer: a ball that grows at every bounce until it fills the circle."""
import pickle
import numpy as np
import cv2
from common5 import *
from gfx import gsprite, add_sprite, text_mask, add_mask, bloom, finish, segment_main
from timewarp import Warp

SIM = pickle.load(open("sim5.pkl", "rb"))
PATH = SIM["path"]
B = SIM["bounces"]
B_T = np.array([b[0] for b in B])
T_FILL, T_END = SIM["t_fill"], SIM["t_end"]
WARP = Warp([(T_FILL - 0.35, T_FILL + 0.3, 0.3)], T_END)
N_FRAMES = int(float(WARP.v_of_t(T_END)) * FPS)
R_END = R * FILL_FRAC
rng = np.random.default_rng(SEED + 9)

yy = np.linspace(0, 1, H, dtype=np.float32)[:, None, None]
BG = (np.array([0.018, 0.02, 0.05], np.float32) * (1 - yy) + np.array([0.035, 0.015, 0.045], np.float32) * yy)
BG = np.broadcast_to(BG, (H, W, 3)).copy()
STARS = rng.uniform([0, 0], [W, H], size=(120, 2))
STARS_A = rng.uniform(0.04, 0.18, 120)
SP_STAR = gsprite(1.2, 4)
SP_FLASH = gsprite(40)
SP_SPARK = gsprite(1.2, 7) + 0.3 * gsprite(3.0, 7)
GOLD = np.array([1.0, 0.82, 0.42], np.float32)

# bounce sparks along the wall
SPARKS = []
for (t, ang, r, sp) in B:
    frac = (r - R0) / (R_END - R0)
    col = hue_col(frac) * 0.5 + 0.5
    for q in range(10):
        a = ang + np.pi + rng.uniform(-1.1, 1.1)       # thrown back inside
        s = rng.uniform(120, 420)
        SPARKS.append((t, CX + np.cos(ang) * R, CY + np.sin(ang) * R, np.cos(a) * s, np.sin(a) * s,
                       rng.uniform(0.2, 0.5), *col))
SPARKS = np.array(SPARKS)
# burst when full: particles flying out of the ring
BURST = []
for q in range(160):
    a = rng.uniform(0, 2 * np.pi)
    s = rng.uniform(250, 900)
    BURST.append((CX + np.cos(a) * R, CY + np.sin(a) * R, np.cos(a) * s, np.sin(a) * s, rng.uniform(0.6, 1.4),
                  rng.uniform(0, 1)))
BURST = np.array(BURST)
yv, xv = np.mgrid[0:H, 0:W].astype(np.float32)


def state(t):
    x = np.interp(t, PATH[:, 0], PATH[:, 1]) + CX
    y = np.interp(t, PATH[:, 0], PATH[:, 2]) + CY
    k = int(np.searchsorted(B_T, t, side="right"))
    r = B[k - 1][2] if k else R0
    return x, y, r, k


def ball(img, x, y, r, col, alpha=1.0, pulse=0.0):
    rr = r * (1 + pulse)
    x0, x1 = int(max(0, x - rr - 3)), int(min(W, x + rr + 4))
    y0, y1 = int(max(0, y - rr - 3)), int(min(H, y + rr + 4))
    if x1 <= x0 or y1 <= y0:
        return
    dx = xv[y0:y1, x0:x1] - x
    dy = yv[y0:y1, x0:x1] - y
    d = np.sqrt(dx * dx + dy * dy)
    inside = np.clip(rr + 0.8 - d, 0, 1.6) / 1.6
    rim = np.clip(1 - np.abs(d - (rr - 4)) / 4.5, 0, 1)
    # soft radial shading: lighter towards the upper-left
    hl = np.clip(1 - np.hypot(dx + rr * 0.35, dy + rr * 0.35) / (rr * 1.1), 0, 1) ** 1.6
    body = inside[:, :, None] * (col * (0.32 + 0.35 * hl[:, :, None]))
    img[y0:y1, x0:x1] += alpha * (body + rim[:, :, None] * (col * 0.6 + 0.5))


def render(fi):
    t = float(WARP.t_of_v(fi / FPS))
    img = BG.copy()
    for (sx, sy), a in zip(STARS, STARS_A):
        add_sprite(img, SP_STAR, sx, sy, (0.7 * a, 0.75 * a, a))
    x, y, r, k = state(t)
    frac = (r - R0) / (R_END - R0)
    full = t >= T_FILL
    col = GOLD if full else hue_col(frac)
    last = B_T[k - 1] if k else -10.0
    ab = t - last
    # ---- arena ring (pulses on each bounce) ----
    layer = np.zeros((H, W, 3), np.uint8)
    ring_col = hue_col(frac, sat=0.45) * (0.75 + 0.4 * np.exp(-ab / 0.1))
    if full:
        ring_col = GOLD * (1.0 + 0.8 * np.exp(-(t - T_FILL) / 0.25))
    cv2.circle(layer, (int(CX), int(CY)), int(R + RING_W / 2), tuple(int(min(255, c * 255)) for c in ring_col),
               RING_W, cv2.LINE_AA)
    img += layer.astype(np.float32) / 255
    # ---- trail: faint outlines of where the ball just was ----
    if not full:
        ol = np.zeros((H, W, 3), np.uint8)
        for i in range(5, 0, -1):
            tb = t - 0.035 * i
            if tb < 0:
                continue
            xb, yb, rb, _ = state(tb)
            cv2.circle(ol, (int(round(xb)), int(round(yb))), int(rb),
                       tuple(int(c * 255 * 0.22 * (1 - i / 6)) for c in col), 2, cv2.LINE_AA)
        img += ol.astype(np.float32) / 255
    # ---- ball ----
    pulse = 0.05 * np.exp(-ab / 0.07) if not full else 0.0
    ball(img, x, y, r, col, 1.0, pulse)
    if k and not full:
        ang = B[k - 1][1]
        add_sprite(img, SP_FLASH, CX + np.cos(ang) * R, CY + np.sin(ang) * R, (col * 0.5 + 0.5) * 0.8 * np.exp(-ab / 0.09))
    # ---- sparks ----
    if len(SPARKS):
        age = t - SPARKS[:, 0]
        sel = (age >= 0) & (age < SPARKS[:, 5])
        for row, a in zip(SPARKS[sel], age[sel]):
            add_sprite(img, SP_SPARK, row[1] + row[3] * a, row[2] + row[4] * a + 600 * a * a,
                       row[6:9] * (1 - a / row[5]) * 1.2)
    if full:
        a = t - T_FILL
        for bx, by, vx, vy, life, h in BURST:
            if a < life:
                c = GOLD * (0.6 + 0.4 * h) + hue_col(h) * 0.3
                add_sprite(img, SP_SPARK, bx + vx * a, by + vy * a + 500 * a * a, c * (1 - a / life) * 1.4)
        img += np.float32(0.18 * np.exp(-a / 0.12))
    # ---- slow-motion zoom ----
    za = float(WARP.slow_amount(t))
    if za > 0.01:
        s = 1 + 0.08 * za
        M = np.float32([[s, 0, (1 - s) * CX], [0, s, (1 - s) * CY]])
        img = cv2.warpAffine(img, M, (W, H), flags=cv2.INTER_LINEAR)
    img = bloom(img, 0.8)
    # ---- HUD ----
    sc = 1 + 0.25 * np.exp(-ab / 0.08)
    m, g = text_mask(str(k), int(round(150 * sc)))
    add_mask(img, m, W / 2, 230, (1, 1, 1))
    add_mask(img, g, W / 2, 230, (0.25, 0.25, 0.25))
    if not full:
        lm, _ = text_mask("REBONDS", 42, bold=False, spacing=9)
        add_mask(img, lm, W / 2, 335, (0.75, 0.75, 0.75))
    else:
        s2 = 1 + 0.35 * np.exp(-(t - T_FILL) / 0.12)
        lm, lg = text_mask("REMPLI !", int(round(60 * s2)), spacing=6)
        add_mask(img, lm, W / 2, 340, GOLD)
        add_mask(img, lg, W / 2, 340, GOLD * 0.5)
    pct = 100 if full else int(round(100 * r / R))
    pm, _ = text_mask(f"{pct} %", 64, mono=True)
    add_mask(img, pm, W / 2, 1640, GOLD if full else (0.92, 0.92, 0.92))
    tm, _ = text_mask("TAILLE", 34, bold=False, spacing=8)
    add_mask(img, tm, W / 2, 1715, (0.6, 0.6, 0.6))
    fade = float(np.clip((N_FRAMES / FPS - fi / FPS) / 0.4, 0, 1))
    return finish(img, fade)


if __name__ == "__main__":
    segment_main(render, N_FRAMES)
