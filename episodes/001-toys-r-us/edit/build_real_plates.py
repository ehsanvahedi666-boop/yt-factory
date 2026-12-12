"""Ep001: turn the 8 CC BY Commons photos into graded 16:9 plates (2560x1440) for the cut.

Inputs : visuals/real_cc/R1..R8.jpg (originals, git-ignored)
Outputs: visuals/real_cc/plates/<plate>.jpg + plates.json (crop boxes, blurs, grade)

Changes made here (crop, face blur, colour grade, grain) are what the description credit
calls "cropped and colour-graded". R8 is NOT used (QA 2026-12-12: soft at 1080p, crowd faces,
third-party billboards); 12.4b uses a second crop of R1 instead.
"""
import json, os
import cv2
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
EP = os.path.dirname(HERE)
SRC = os.path.join(EP, "visuals", "real_cc")
OUT = os.path.join(SRC, "plates")
W, H = 2560, 1440

# plate: (source, x0, y0, crop width) ; crop height = width * 9/16
PLATES = {
    "R1_3.9_flagship":       ("R1", 0,    260, 5200),
    "R1b_12.4b_ferriswheel": ("R1", 1900, 0,   3300),
    "R2_8.1_storefront":     ("R2", 0,    90,  2572),
    "R3_11.1_waterbury":     ("R3", 0,    620, 5152),
    "R4_11.3_closingsale":   ("R4", 0,    380, 4032),
    "R5_11.4_southmiami":    ("R5", 0,    180, 4032),
    "R6_11.6_caution":       ("R6", 0,    560, 4032),
    "R7_12.1_emptyaisle":    ("R7", 0,    480, 4032),
}
# identifiable faces in source pixels: (source, cx, cy, radius)
FACES = [("R4", 1429, 1664, 75), ("R4", 1694, 1690, 65)]
# chroma kept (R2 is an HDR-processed, over-saturated original)
CHROMA = {"R2": 0.62}
DEFAULT_CHROMA = 0.82


def blur_faces(img, src):
    for s, cx, cy, r in FACES:
        if s != src:
            continue
        x0, y0, x1, y1 = cx - r, cy - r, cx + r, cy + r
        roi = img[y0:y1, x0:x1]
        small = cv2.resize(roi, (8, 8), interpolation=cv2.INTER_AREA)
        pix = cv2.resize(small, (roi.shape[1], roi.shape[0]), interpolation=cv2.INTER_NEAREST)
        pix = cv2.GaussianBlur(pix, (0, 0), r / 6)
        mask = np.zeros(roi.shape[:2], np.uint8)
        cv2.circle(mask, (r, r), r, 255, -1)
        mask = cv2.GaussianBlur(mask, (0, 0), r / 8)
        m = cv2.merge([mask] * 3)
        img[y0:y1, x0:x1] = (roi * (255 - m.astype(np.uint16)) // 255 + pix * m.astype(np.uint16) // 255).astype(np.uint8)
    return img


def grade(img, src):
    lab = cv2.cvtColor(img, cv2.COLOR_BGR2LAB)
    L, A, B = cv2.split(lab)
    k = CHROMA.get(src, DEFAULT_CHROMA)
    lut_ab = np.clip(128 + (np.arange(256) - 128) * k, 0, 255).astype(np.uint8)
    # gentle S-curve on lightness, slightly lifted blacks (matches the AI stills' film look)
    x = np.arange(256) / 255.0
    curve = 0.03 + 0.95 * (x - 0.045 * np.sin(2 * np.pi * x))
    lut_l = np.clip(curve * 255, 0, 255).astype(np.uint8)
    lab = cv2.merge([cv2.LUT(L, lut_l), cv2.LUT(A, lut_ab), cv2.LUT(B, lut_ab)])
    out = cv2.cvtColor(lab, cv2.COLOR_LAB2BGR)
    rng = np.random.default_rng(7)
    grain = rng.normal(0, 3.2, out.shape[:2]).astype(np.int16)
    out = np.clip(out.astype(np.int16) + grain[..., None], 0, 255).astype(np.uint8)
    return out


def main():
    os.makedirs(OUT, exist_ok=True)
    cache, log = {}, {}
    for name, (src, x0, y0, cw) in PLATES.items():
        if src not in cache:
            cache[src] = blur_faces(cv2.imread(os.path.join(SRC, src + ".jpg")), src)
        img = cache[src]
        ch = round(cw * 9 / 16)
        assert x0 + cw <= img.shape[1] and y0 + ch <= img.shape[0], (name, img.shape)
        crop = img[y0:y0 + ch, x0:x0 + cw]
        interp = cv2.INTER_AREA if cw >= W else cv2.INTER_CUBIC
        plate = grade(cv2.resize(crop, (W, H), interpolation=interp), src)
        cv2.imwrite(os.path.join(OUT, name + ".jpg"), plate, [cv2.IMWRITE_JPEG_QUALITY, 95])
        log[name] = dict(source=src, crop=[x0, y0, cw, ch], upscaled=cw < W,
                         chroma=CHROMA.get(src, DEFAULT_CHROMA),
                         faces_blurred=sum(1 for f in FACES if f[0] == src))
        print(name, log[name])
    json.dump(log, open(os.path.join(OUT, "plates.json"), "w"), indent=1)


if __name__ == "__main__":
    main()
