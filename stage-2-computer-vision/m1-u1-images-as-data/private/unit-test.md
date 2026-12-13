# m1-u1 Images as data: unit test (private)

For examiners only. The test takes about 75 minutes and is run after the unit notebook is complete and saved
on Kaggle. It checks understanding, not memory: every part can be passed without notes by a learner who
understands the unit.

| Part | Time | Format | Pass mark |
|---|---|---|---|
| A. Concept quiz | 15 min | 12 short questions, closed book | 9 of 12 |
| B. Practical | 40 min | `practical_starter.py`, NumPy and Pillow only, no AI tools | 5 of 5 functions (4 of 5 with a clear viva explanation) |
| C. Viva | 15 min | 3 questions from the bank below, plus a walk-through of one notebook cell | Average 3 or more, no answer below 2 |
| D. Paper card | take-home, 1 page | Dodge and Karam (2016) | Complete and specific |

---

## Part A. Concept quiz (answers below the line)

1. A Bayer sensor has 12 million photosites. How many red, green and blue measurements does it make?
2. Which colour filter appears twice in each Bayer tile, and why?
3. A surface reflects 18% of the light. Roughly which 8-bit value does sRGB store for it: 46, 118 or 200?
4. What is the shape of a batch of 16 RGB images of size 224 x 224 in NumPy order, and in PyTorch order?
5. `np.uint8(250) + np.uint8(10)` gives what value, and why?
6. An image read with `cv2.imread` is passed straight to a model pretrained on RGB. Will Python raise an error?
7. How much memory does a 1024 x 768 RGB image need as `uint8`, and as `float32`?
8. Name the two channels in which JPEG stores colour, and the usual subsampling scheme.
9. In which JPEG step is information lost?
10. A CT slice has values 0 to 4095. What does `astype(np.uint8)` do to the value 2100?
11. Two images have MSE 25 on a 0 to 255 scale. What is the PSNR, to one decimal place?
12. Which colour space is designed so that equal distances look like roughly equal colour differences?

---

**Answers.**
1. 3 million red, 6 million green, 3 million blue (one colour per photosite).
2. Green, because human vision is most sensitive to green, so green carries most of the luminance detail.
3. About 118.
4. NumPy: `(16, 224, 224, 3)`; PyTorch: `(16, 3, 224, 224)`.
5. 4, because `uint8` arithmetic wraps around: 260 - 256 = 4 (NumPy may print an overflow warning).
6. No. The channels are silently swapped; accuracy drops without any error.
7. 1024 x 768 x 3 = 2,359,296 bytes (about 2.25 MB) as `uint8`; four times that (about 9 MB) as `float32`.
8. Cb and Cr; 4:2:0 (half width and half height).
9. Quantisation of the DCT coefficients.
10. It keeps the remainder after division by 256: 2100 - 8 x 256 = 52.
11. 10 log10(255^2 / 25) = 10 log10(2601) = 34.2 dB.
12. CIE Lab.

---

## Part B. Practical

Give the candidate `practical_starter.py` on a fresh Kaggle notebook (CPU, internet off). After 40 minutes,
save the candidate's file and run:

```bash
python hidden_tests.py candidate.py
```

The tests use random inputs with a fixed seed and compare with `reference_solution.py`.

| Function | What it checks |
|---|---|
| `bayer_rggb` | Indexing with slices; the RGGB layout |
| `quantise` | Integer step arithmetic; the mid-step rule |
| `brighten` | Saturating arithmetic on any shape (the overflow trap) |
| `window` | The display window formula for 12-bit data |
| `jpeg_psnr` | In-memory JPEG encoding with Pillow; PSNR in float64 |

---

## Part C. Viva bank with model answers

Score each answer with the rubric: 1 cannot explain; 2 recalls terms only; 3 explains correctly with an example;
4 links to other ideas and names limits; 5 could teach it and design a test of it.

1. **Why is a colour photo an estimate rather than a measurement?**
   A score of 3 names the colour filter array and demosaicing. A 4 adds white balance and the tone curve, and
   notes that every camera's pipeline differs. A 5 connects this to domain shift between devices and proposes a
   test (for example, the same scene from two phones, compared after linearisation).
2. **A model trained on PNG images is tested on JPEG images from the web. What could go wrong, and how would
   it be measured?**
   3: JPEG artefacts change the input. 4: names blocking, ringing and chroma loss, and the risk of a shortcut if
   classes differ in compression. 5: designs a controlled test (the same test set at several JPEG qualities,
   accuracy against quality, with error bars) and suggests JPEG augmentation.
3. **How should a 12-bit CT scan be prepared for a CNN pretrained on 8-bit photos?**
   3: windowing, not `astype`. 4: chooses a clinically meaningful window, or several windows stacked as
   channels, and reports the choice. 5: proposes an ablation of window settings and cites practice
   (for example, Lee et al., 2018).
4. **Why does JPEG use YCbCr and chroma subsampling?**
   3: the eye is less sensitive to colour detail. 4: explains 4:2:0 and why the fine colour in a JPEG is mostly
   interpolated. 5: names the consequence for small coloured structures and how to test it.
5. **What does PSNR miss?**
   3: it treats all pixel errors equally. 4: does not match perception; names SSIM or LPIPS. 5: argues that
   the downstream task metric matters most, and how to report both.
6. **Walk through Code 1.1.12 (the 12-bit scan).** The candidate explains each of the three displays and
   predicts the output if the window centre were moved to 1800.

---

## Part D. Paper card

Paper: Dodge, S., and Karam, L. (2016). Understanding how image quality affects deep neural networks. *QoMEX*.

One page with five headings: **Claim** (one sentence), **Method** (models, distortions, data), **Evidence**
(the key result, with numbers), **One weakness** (what the study does not show), **How I would test it**
(one experiment with a current model, for example a ViT or ConvNeXt, on JPEG and noise).

A complete card is specific: it quotes numbers, names the distortions and proposes an experiment that could
fail.
