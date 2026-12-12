"""Upscale AI stills x2 with FSRCNN (EDSR was ~10 min/image on 2 CPUs), then fit to 2560x1440 (16:9 cover crop).

Usage: python3 pipeline/upscale_stills.py SRC_DIR DST_DIR
Each SRC_DIR/<name>.png|jpg becomes DST_DIR/<name>.png. Existing outputs are skipped.
Model: /home/claude/models/FSRCNN_x2.pb. Tiles of 256 px with 16 px overlap keep memory low.
"""
import os
import sys
import cv2
import numpy as np

MODEL = "/home/claude/models/FSRCNN_x2.pb"
OUT_W, OUT_H = 2560, 1440
TILE, PAD = 256, 16


def edsr_x2(img, sr):
    h, w = img.shape[:2]
    out = np.zeros((h * 2, w * 2, 3), np.uint8)
    for y in range(0, h, TILE):
        for x in range(0, w, TILE):
            y0, x0 = max(0, y - PAD), max(0, x - PAD)
            y1, x1 = min(h, y + TILE + PAD), min(w, x + TILE + PAD)
            up = sr.upsample(img[y0:y1, x0:x1])
            ty, tx = (y - y0) * 2, (x - x0) * 2
            th, tw = min(TILE, h - y) * 2, min(TILE, w - x) * 2
            out[y * 2:y * 2 + th, x * 2:x * 2 + tw] = up[ty:ty + th, tx:tx + tw]
    return out


def cover(img, w, h):
    ih, iw = img.shape[:2]
    s = max(w / iw, h / ih)
    r = cv2.resize(img, (round(iw * s), round(ih * s)), interpolation=cv2.INTER_AREA if s < 1 else cv2.INTER_CUBIC)
    y0, x0 = (r.shape[0] - h) // 2, (r.shape[1] - w) // 2
    return r[y0:y0 + h, x0:x0 + w]


def main(src, dst):
    os.makedirs(dst, exist_ok=True)
    sr = cv2.dnn_superres.DnnSuperResImpl_create()
    sr.readModel(MODEL)
    sr.setModel("fsrcnn", 2)
    for f in sorted(os.listdir(src)):
        name, ext = os.path.splitext(f)
        if ext.lower() not in (".png", ".jpg", ".jpeg"):
            continue
        out = os.path.join(dst, name + ".png")
        if os.path.exists(out):
            continue
        img = cv2.imread(os.path.join(src, f))
        up = edsr_x2(img, sr) if img.shape[1] < OUT_W else img
        fit = cover(up, OUT_W, OUT_H)
        blur = cv2.GaussianBlur(fit, (0, 0), 1.2)
        fit = cv2.addWeighted(fit, 1.35, blur, -0.35, 0)  # light unsharp mask
        cv2.imwrite(out + ".tmp.png", fit)
        os.replace(out + ".tmp.png", out)
        print(name, img.shape[1], "->", OUT_W, flush=True)


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
