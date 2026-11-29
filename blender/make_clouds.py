"""Split the site's sky into a still sky and a layer of clouds that can drift:  python blender/make_clouds.py
Reads preview/site/sky.jpg (see sky.py), writes sky_base.jpg and sky_clouds.webp beside it. Needs Pillow and numpy.
With the layer at rest the two add up to nearly the original picture."""
import os

import numpy as np
from PIL import Image

SITE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "preview", "site")


def box(a, r, axis, mode):
    """Mean over 2r+1 samples along one axis."""
    pad = [(0, 0)] * a.ndim
    pad[axis] = (r + 1, r)
    c = np.cumsum(np.pad(a, pad, mode=mode), axis=axis, dtype=np.float64)
    n = a.shape[axis]
    hi = np.take(c, range(2 * r + 1, 2 * r + 1 + n), axis=axis)
    return (hi - np.take(c, range(0, n), axis=axis)) / (2 * r + 1)


def blur(a, rx, ry):
    for _ in range(3):
        a = box(box(a, rx, 1, "wrap"), ry, 0, "edge")          # the panorama closes on itself sideways
    return a


def main():
    sky = np.asarray(Image.open(os.path.join(SITE, "sky.jpg")).convert("RGB"), np.float64) / 255
    h = sky.shape[0] // 2
    up = sky[:h]                                               # zenith at the top, horizon at the bottom
    # open blue sky: where a pixel is nearly as blue as the bluest of its height
    blue = up[..., 2] - up[..., 0]
    ref = blur(np.repeat(np.percentile(blue, 88, axis=1)[:, None], 8, axis=1), 0, 6)[:, :1]
    open_sky = np.clip((blue - ref * .72) / (ref * .2 + .02), 0, 1) ** 2
    # the sky behind the clouds: a smooth blue (with the glow round the sun), taken only from well inside the open
    # patches, so that no outline of a cloud stays behind when it moves on
    open_sky *= np.clip((blur(open_sky[..., None], 7, 5)[..., 0] - .6) / .3, 0, 1)
    base = np.zeros_like(up)
    have = np.zeros(up.shape[:2] + (1,))
    for rx, ry in ((70, 9), (150, 18), (320, 36), (620, 70)):
        w = blur(open_sky[..., None], rx, ry)
        guess = blur(up * open_sky[..., None], rx, ry) / np.maximum(w, 1e-6)
        take = np.clip(w / .1, 0, 1) * (1 - have)
        base += guess * take
        have += take
    rows = (up * open_sky[..., None]).sum(1) / np.maximum(open_sky.sum(1), 1e-6)[:, None]
    base += rows[:, None, :] * (1 - have)
    base = blur(base, 18, 3)
    # how much of each pixel is cloud: by its red, the colour that differs most between blue sky and white cloud
    a = np.clip((up[..., 0] - base[..., 0] - .025) / np.maximum(.93 - base[..., 0], .08), 0, 1) ** .85
    # at least as much as is needed for the cloud's own colour to stay within range
    need = np.maximum((up - base) / np.maximum(1 - base, 1e-3), (base - up) / np.maximum(base, 1e-3)).max(2)
    solid = np.clip((a - .02) / .1, 0, 1)
    a = np.maximum(a, np.clip(need, 0, 1) * solid)
    cloud = np.clip((up - (1 - a[..., None]) * base) / np.maximum(a[..., None], 1e-3), 0, 1)
    cloud[a < .004] = 1.0
    still = sky.copy()
    low = np.clip((np.arange(h) - h * .82) / (h * .14), 0, 1)[:, None, None]      # the haze at the horizon stays as it is
    still[:h] = base * (1 - low) + np.where(a[..., None] < .02, up, base) * low
    Image.fromarray((still * 255 + .5).astype(np.uint8)).save(os.path.join(SITE, "sky_base.jpg"), quality=88, optimize=True)
    rgba = np.dstack([cloud, a])
    Image.fromarray((rgba * 255 + .5).astype(np.uint8), "RGBA").save(os.path.join(SITE, "sky_clouds.webp"), quality=70, alpha_quality=72, method=6)
    back = base * (1 - a[..., None]) + cloud * a[..., None]
    err = np.abs(back - up)
    print("cloud share %.2f, mean error %.4f" % (a.mean(), err.mean()),
          {n: os.path.getsize(os.path.join(SITE, n)) // 1024 for n in ("sky.jpg", "sky_base.jpg", "sky_clouds.webp")})


if __name__ == "__main__":
    main()
