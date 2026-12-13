"""Reference solution for the m1-u1 practical. Private: examiners only."""
import io

import numpy as np
from PIL import Image


def bayer_rggb(rgb):
    """RGGB mosaic of an RGB uint8 image: R at (even, even), G at (even, odd) and (odd, even), B at (odd, odd)."""
    h, w, _ = rgb.shape
    out = np.zeros((h, w), dtype=np.uint8)
    out[0::2, 0::2] = rgb[0::2, 0::2, 0]
    out[0::2, 1::2] = rgb[0::2, 1::2, 1]
    out[1::2, 0::2] = rgb[1::2, 0::2, 1]
    out[1::2, 1::2] = rgb[1::2, 1::2, 2]
    return out


def quantise(img, bits):
    """Uniform mid-step quantiser for uint8 input: step = 256 / 2**bits, value = step * floor(x / step) + step / 2."""
    step = 256 // (2 ** bits)
    return ((img.astype(np.int32) // step) * step + step // 2).astype(np.uint8)


def brighten(img, value):
    """Add a (possibly negative) integer to a uint8 image of any shape, saturating at 0 and 255."""
    return np.clip(img.astype(np.int32) + int(value), 0, 255).astype(np.uint8)


def window(img, centre, width):
    """Display window for a 12- or 16-bit image: 255 * clip((x - (c - w/2)) / w, 0, 1), rounded, as uint8."""
    x = (img.astype(np.float64) - (centre - width / 2)) / width
    return np.round(255 * np.clip(x, 0, 1)).astype(np.uint8)


def jpeg_psnr(rgb, quality):
    """Encode an RGB uint8 image as JPEG with Pillow at the given quality, decode it, and return the PSNR in dB."""
    buffer = io.BytesIO()
    Image.fromarray(rgb).save(buffer, format="JPEG", quality=quality)
    decoded = np.array(Image.open(io.BytesIO(buffer.getvalue())))
    mse = np.mean((rgb.astype(np.float64) - decoded.astype(np.float64)) ** 2)
    return float("inf") if mse == 0 else float(10 * np.log10(255.0 ** 2 / mse))
