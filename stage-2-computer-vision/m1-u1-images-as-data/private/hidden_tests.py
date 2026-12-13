"""Hidden tests for the m1-u1 practical. Private: examiners only.

Usage:  python hidden_tests.py path/to/candidate.py
The candidate file must define the five functions in practical_starter.py.
"""
import importlib.util
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
import reference_solution as ref  # noqa: E402


def load(path):
    spec = importlib.util.spec_from_file_location("candidate", path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def same_uint8(out, expected, tol=0):
    assert isinstance(out, np.ndarray), f"returned {type(out).__name__}, not a NumPy array"
    assert out.dtype == np.uint8, f"dtype is {out.dtype}, expected uint8"
    assert out.shape == expected.shape, f"shape is {out.shape}, expected {expected.shape}"
    diff = np.abs(out.astype(int) - expected.astype(int)).max()
    assert diff <= tol, f"values differ by up to {diff}"


def main():
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    cand = load(sys.argv[1])
    rng = np.random.default_rng(2026)
    rgb = rng.integers(0, 256, size=(64, 48, 3), dtype=np.uint8)
    gray = rng.integers(0, 256, size=(37, 53), dtype=np.uint8)
    scan = rng.integers(0, 4096, size=(40, 40)).astype(np.uint16)
    smooth = np.clip(np.add.outer(np.arange(96), np.arange(128)) * 0.8, 0, 255).astype(np.uint8)
    smooth_rgb = np.stack([smooth, smooth[::-1], np.flipud(smooth)[:, ::-1]], axis=-1)

    tests = {
        "bayer_rggb": [lambda: same_uint8(cand.bayer_rggb(rgb), ref.bayer_rggb(rgb))],
        "quantise": [lambda b=b: same_uint8(cand.quantise(gray, b), ref.quantise(gray, b)) for b in (1, 2, 3, 4, 8)],
        "brighten": [lambda v=v, im=im: same_uint8(cand.brighten(im, v), ref.brighten(im, v))
                     for v in (100, -80, 0, 255) for im in (gray, rgb)],
        "window": [lambda c=c, w=w: same_uint8(cand.window(scan, c, w), ref.window(scan, c, w), tol=1)
                   for c, w in ((2048, 400), (1000, 2000), (3500, 50))],
        "jpeg_psnr": [lambda q=q: np.testing.assert_allclose(cand.jpeg_psnr(smooth_rgb, q),
                                                             ref.jpeg_psnr(smooth_rgb, q), rtol=1e-9)
                      for q in (90, 50, 10)],
    }
    total = passed = 0
    for name, cases in tests.items():
        ok = 0
        for case in cases:
            try:
                case()
                ok += 1
            except NotImplementedError:
                print(f"  {name}: not implemented")
                break
            except Exception as err:  # report the first failure for each function
                print(f"  {name}: {type(err).__name__}: {str(err).splitlines()[0][:120]}")
                break
        status = "PASS" if ok == len(cases) else "FAIL"
        print(f"{status}  {name:<12} {ok}/{len(cases)} cases")
        total += 1
        passed += ok == len(cases)
    print(f"\nScore: {passed}/{total} functions. Practical passes at 5/5 (4/5 with a clear explanation in the viva).")


if __name__ == "__main__":
    main()
