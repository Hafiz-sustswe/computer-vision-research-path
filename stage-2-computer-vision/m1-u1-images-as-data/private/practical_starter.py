"""m1-u1 practical: five functions, 40 minutes, from scratch.

Rules: NumPy and Pillow only (no OpenCV or scikit-image for the answers). Documentation is allowed; AI tools
are not. Each function is tested against hidden reference results with random inputs.
"""
import io

import numpy as np
from PIL import Image


def bayer_rggb(rgb):
    """Return the RGGB Bayer mosaic of an RGB uint8 image of shape (H, W, 3) with even H and W.

    Tile layout:  R G
                  G B
    Output: uint8 array of shape (H, W).
    """
    raise NotImplementedError


def quantise(img, bits):
    """Uniform mid-step quantiser for a uint8 image and 1 <= bits <= 8.

    step = 256 / 2**bits; each value x becomes step * floor(x / step) + step / 2 (integer arithmetic).
    Output: uint8, same shape.
    """
    raise NotImplementedError


def brighten(img, value):
    """Add an integer value (it may be negative) to a uint8 image of any shape.

    Results must saturate at 0 and 255 (no wrap-around). Output: uint8, same shape.
    """
    raise NotImplementedError


def window(img, centre, width):
    """Display window for a 12- or 16-bit image (uint16).

    display = 255 * clip((x - (centre - width / 2)) / width, 0, 1), rounded to the nearest integer.
    Output: uint8, same shape.
    """
    raise NotImplementedError


def jpeg_psnr(rgb, quality):
    """Encode an RGB uint8 image as JPEG with Pillow at the given quality, decode it, and return the PSNR (dB).

    Use MAX = 255 and compute in float64. Return float('inf') if the decoded image is identical.
    """
    raise NotImplementedError
