"""2.5D camera moves on a still, driven by a depth map (Depth Anything V2 small, Apache-2.0).
Writes an mp4 plate at 1920x1080/30. Usage: python3 parallax.py P01 | P02"""
import cv2, numpy as np, subprocess, sys, math
W, H, FPS = 1920, 1080, 30
name = sys.argv[1]

def ease(t):  # easeInOutSine
    return 0.5 - 0.5 * math.cos(math.pi * min(1, max(0, t)))

def plate(src, depth, frames, cam, extra=None, out="out.mp4", pre=None):
    img = cv2.imread(src)
    img = cv2.resize(img, (int(W * 1.0), int(H * 1.0)), interpolation=cv2.INTER_AREA) if img.shape[1] > W * 1.4 else cv2.resize(img, (W, H), interpolation=cv2.INTER_LANCZOS4)
    d = np.load(depth).astype(np.float32)
    d = cv2.resize(d, (W, H), interpolation=cv2.INTER_LINEAR)
    d = cv2.GaussianBlur(d, (0, 0), 3)  # soften depth edges -> no tearing
    ys, xs = np.mgrid[0:H, 0:W].astype(np.float32)
    cx, cy = W / 2, H / 2
    ff = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                           "-c:v", "libx264", "-preset", "veryfast", "-crf", "12", "-pix_fmt", "yuv420p", out], stdin=subprocess.PIPE)
    for f in range(frames):
        t = ease(f / (frames - 1))
        s_far, s_near, dx, dy, fx, fy = cam(t)
        # per-pixel scale & shift by depth (1 = near)
        s = s_far + (s_near - s_far) * d
        mx = cx + fx + (xs - cx - fx) / s - dx * d
        my = cy + fy + (ys - cy - fy) / s - dy * d
        # second pass: resample depth at source position for accuracy
        d2 = cv2.remap(d, mx, my, cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
        s = s_far + (s_near - s_far) * d2
        mx = cx + fx + (xs - cx - fx) / s - dx * d2
        my = cy + fy + (ys - cy - fy) / s - dy * d2
        srcf = pre(img, f) if pre else img
        fr = cv2.remap(srcf, mx, my, cv2.INTER_CUBIC, borderMode=cv2.BORDER_REFLECT)
        if extra: fr = extra(fr, f, d2)
        ff.stdin.write(fr.tobytes())
    ff.stdin.close(); ff.wait()

rng = np.random.default_rng(7)

if name == "P01":
    # 0:00-0:04.84 + 10-frame tail for the transition. Slow dolly toward the store, slight drift right.
    N = 158
    drops = [dict(x=rng.uniform(-200, W + 200), y=rng.uniform(-H, H), z=rng.uniform(0.2, 1.0)) for _ in range(380)]
    src_full = cv2.imread("P01_d_2x.png")
    base = cv2.resize(src_full, (W, H), interpolation=cv2.INTER_AREA)
    hsv = cv2.cvtColor(base, cv2.COLOR_BGR2HSV)
    dep = cv2.resize(np.load("P01_d_depth.npy"), (W, H))
    # store window light mask: warm, lit, far, in the building band (not the lamp, not the wet-ground reflections)
    win = ((hsv[..., 0] >= 6) & (hsv[..., 0] <= 30) & (hsv[..., 1] > 90) & (hsv[..., 2] > 80) & (dep < 0.3)).astype(np.float32)
    win[: int(H * 0.385)] = 0; win[int(H * 0.505):] = 0; win[:, : int(W * 0.27)] = 0
    win = cv2.GaussianBlur(cv2.morphologyEx(win, cv2.MORPH_CLOSE, np.ones((9, 9), np.uint8)), (0, 0), 3)
    cv2.imwrite("p01_winmask.png", (win * 255).astype(np.uint8))
    def pre(img, f):
        # windows go dark on "close," (4.00 s -> 4.40 s): frames 118-134; applied before the camera move so it stays aligned
        k = min(1, max(0, (f - 118) / 16)); k = k * k * (3 - 2 * k)
        if k <= 0: return img
        m = (win * 0.8 * k)[..., None]
        return (img.astype(np.float32) * (1 - m)).clip(0, 255).astype(np.uint8)
    def extra(fr, f, d2):
        # rain: three depths, slight wind; visible mostly where there is light to catch (lamp, sky glow)
        lay = np.zeros(fr.shape[:2], np.float32)
        for r in drops:
            sp = 38 + 60 * r["z"]; L = 16 + 50 * r["z"]
            y = (r["y"] + f * sp) % (H + 400) - 200; x = r["x"] + f * 3 * r["z"] - y * 0.12
            cv2.line(lay, (int(x), int(y)), (int(x - L * 0.12), int(y + L)), 0.35 + 0.65 * r["z"], 1 if r["z"] < 0.75 else 2, cv2.LINE_AA)
        lay = cv2.GaussianBlur(lay, (0, 0), 1.0)
        light = cv2.GaussianBlur(cv2.cvtColor(fr, cv2.COLOR_BGR2GRAY), (0, 0), 25).astype(np.float32) / 255
        amt = (lay * (0.10 + 0.9 * light ** 0.8) * 150)[..., None]
        tint = np.array([0.85, 0.92, 1.0], np.float32)
        return (fr.astype(np.float32) + amt * tint).clip(0, 255).astype(np.uint8)
    plate("P01_d_2x.png", "P01_d_depth.npy", N, lambda t: (1.06 + 0.035 * t, 1.08 + 0.13 * t, -18 + 46 * t, 4 - 10 * t, 0, 40), extra, "P01_plate.mp4", pre)
elif name == "P02":
    # 0:35.10-0:40.20 (+ in/out overlap). Low dolly down the empty aisle toward the toy box.
    N = 170
    plate("P02_d_2x.png", "P02_d_depth.npy", N, lambda t: (1.05 + 0.04 * t, 1.07 + 0.16 * t, 22 - 40 * t, -6 + 14 * t, -130, 160), None, "P02_plate.mp4")
