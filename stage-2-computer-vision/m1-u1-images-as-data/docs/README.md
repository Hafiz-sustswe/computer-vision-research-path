# m1-u1 Images as data

Module 1: Images and image processing · Days 1 to 2 (13 to 14 December 2026) · Level 1: Foundations

A model never sees a scene. It sees a grid of numbers produced by a camera pipeline, stored with a data type,
a value range, a channel order and a file format. Most silent bugs in vision code are mistakes about those
numbers. This unit makes them visible: how a camera forms an image, what an image array is, sampling,
quantisation and bit depth, colour spaces, and what JPEG does to the pixels.

The unit is told as a story: Rafi, a new member of a small vision lab, loses two days to a channel-order bug,
and Nila, a senior researcher, walks him through what an image really is.

## Learning outcomes

After this unit, a learner can:

1. Explain how a camera turns light into an array of numbers (Bayer filter, demosaicing, white balance, tone
   curve, compression).
2. Inspect any image's shape, data type and value range, and avoid the common pixel bugs (BGR order,
   `uint8` overflow, `[row, col]` versus `(x, y)`, 12-bit to 8-bit conversion).
3. Explain sampling, quantisation and bit depth, and display a 12-bit image with a window.
4. Convert between RGB, grayscale, HSV, Lab and YCbCr, and say when each one is useful.
5. Explain how JPEG compresses an image, measure the damage with PSNR, and recognise its artefacts.

## Files

| File | Contents |
|---|---|
| [`../m1-u1-images-as-data.ipynb`](../m1-u1-images-as-data.ipynb) | The unit: 18 numbered code examples, 15 figures, 5 tasks, self-check, review questions, research use, references |
| [`m1-u1-images-as-data.pdf`](m1-u1-images-as-data.pdf) | PDF export of the notebook (26 pages) for reading and printing |
| [`resources.md`](resources.md) | 7 books, 5 lecture series and videos, 10 tutorials and references, 26 papers, 4 datasets, tools |
| [`notes/`](notes/) | Notes from extra resources studied for this unit |
| `../private/` | Solutions notebook, unit test, practical and hidden tests (not for learners) |

## Can do

- Convert RGB to Lab and back with an error below one grey level.
- Explain why `uint8` arithmetic overflows and how to avoid it.

## Study order

1. Watch Nayar's "Image Formation" and "Image Sensing" lectures, or read Szeliski Sections 2.2 and 2.3
   (about 60 minutes).
2. Work through the notebook on Kaggle with a CPU session (about 90 minutes).
3. Complete tasks W1 to C1, run the self-check, then answer the review questions without notes.
4. Save a Kaggle version and log the session.
5. Take the unit test in `private/` with an examiner.

## Data

Only scikit-image's bundled sample images are used (public domain or CC0). No download or internet access is
needed.

## In research

Colour normalisation is a standard step in histopathology. Compression differences can become shortcuts in
forgery and deepfake detection. Medical images carry 12 to 16 bits, and the conversion to 8 bits is a
modelling choice that papers must report. Current work learns directly from RAW sensor data.

**Next unit:** m1-u2 Point operations and histograms.
