# Resources: m1-u1 Images as data

Resources marked **(core)** are used in the notebook. The rest go deeper or show the topic in research. New
resources found while studying are added under [Added while studying](#added-while-studying), with notes in
[notes/](notes/).

## Books and chapters

| Resource | Where | Focus |
|---|---|---|
| **(core)** Torralba, Isola and Freeman (2024), *Foundations of Computer Vision*, MIT Press, chapters 5 to 8 | [visionbook.mit.edu](https://visionbook.mit.edu) (free) | Image formation, cameras, colour |
| **(core)** Szeliski (2022), *Computer Vision: Algorithms and Applications*, 2nd ed., Sections 2.2 and 2.3 | [szeliski.org/Book](https://szeliski.org/Book/) (free PDF) | Photometric image formation; the digital camera: sampling, aliasing, colour, compression |
| **(core)** Gonzalez and Woods (2018), *Digital Image Processing*, 4th ed., Section 2.4 and Chapter 6 | Print | Sampling and quantisation; colour models |
| Burger and Burge (2022), *Digital Image Processing: An Algorithmic Introduction*, 3rd ed., Springer | Print | Digital images, colour images and colour spaces, with code |
| Forsyth and Ponce (2012), *Computer Vision: A Modern Approach*, 2nd ed., Pearson | Print | Cameras, light, shading and colour |
| Poynton (2012), *Digital Video and HD: Algorithms and Interfaces*, 2nd ed., Morgan Kaufmann | Print | Gamma, luma, YCbCr, chroma subsampling: the standard reference |
| Durand, online computational photography notes (MIT), "Fundamentals: colour technology" | [people.csail.mit.edu/fredo/comp-photo-book](https://people.csail.mit.edu/fredo/comp-photo-book/02-fundamentals-09-color-technology) | Interactive demos of gamma and bit depth |

## Lectures and videos

| Resource | Where | Focus |
|---|---|---|
| **(core)** Nayar, *First Principles of Computer Vision*: "Image Formation" and "Image Sensing" | [fpcv.cs.columbia.edu](https://fpcv.cs.columbia.edu/) and YouTube | Lenses, sensors, colour sensing, noise, dynamic range |
| Radke, ECSE-4540 *Digital Image Processing* (RPI, 2015) | YouTube | Human vision and colour, image acquisition, sampling and quantisation |
| Reducible (2022), "The Unreasonable Effectiveness of JPEG: A Signal Processing Approach" | [YouTube](https://www.youtube.com/watch?v=0me3guauqOU) | YCbCr, chroma subsampling, DCT, quantisation, entropy coding |
| Computerphile (Mike Pound), "Capturing Digital Images (The Bayer Filter)" | YouTube | The colour filter array and demosaicing |
| Computerphile (Mike Pound), "Colourspaces (JPEG Pt0)", "JPEG 'files' & Colour (JPEG Pt1)", "JPEG DCT, Discrete Cosine Transform (JPEG Pt2)" | YouTube | JPEG step by step |

## Tutorials, blogs and documentation

| Resource | Where | Focus |
|---|---|---|
| **(core)** LearnOpenCV, "Color spaces in OpenCV (C++ / Python)" | [learnopencv.com](https://learnopencv.com/color-spaces-in-opencv-cpp-python/) | Colour spaces in practice, colour-based segmentation |
| **(core)** scikit-image, "Image data types and what they mean" | [scikit-image.org](https://scikit-image.org/docs/stable/user_guide/data_types.html) | dtype conventions, safe conversion |
| OpenCV, "Changing Colorspaces" tutorial | [docs.opencv.org](https://docs.opencv.org/4.x/df/d9d/tutorial_py_colorspaces.html) | `cvtColor`, HSV object tracking |
| OpenCV, "Color conversions" reference | [docs.opencv.org](https://docs.opencv.org/4.x/de/d25/imgproc_color_conversions.html) | Exact formulas, including Bayer patterns |
| Pillow, "Image file formats" | [pillow.readthedocs.io](https://pillow.readthedocs.io/en/stable/handbook/image-file-formats.html) | JPEG options: quality, subsampling, progressive |
| Cambridge in Colour, "Digital camera sensors" | [cambridgeincolour.com](https://www.cambridgeincolour.com/tutorials/camera-sensors.htm) | Photosites, Bayer array, demosaicing artefacts |
| Cambridge in Colour, "Gamma correction" | [cambridgeincolour.com](https://www.cambridgeincolour.com/tutorials/gamma-correction.htm) | Why images are gamma encoded |
| Novak (2016), "What every coder should know about gamma" | [blog.johnnovak.net](https://blog.johnnovak.net/2016/09/21/what-every-coder-should-know-about-gamma/) | Linear vs gamma-encoded values, with a quiz |
| Poynton, "Gamma FAQ" and "Colour FAQ" | [poynton.ca/GammaFAQ.html](https://poynton.ca/GammaFAQ.html), [poynton.ca/faq](https://poynton.ca/faq/) | Short, precise answers on gamma, luma and colour |
| Wikipedia quick references | [Bayer filter](https://en.wikipedia.org/wiki/Bayer_filter), [Demosaicing](https://en.wikipedia.org/wiki/Demosaicing), [sRGB](https://en.wikipedia.org/wiki/SRGB), [CIELAB](https://en.wikipedia.org/wiki/CIELAB_color_space), [YCbCr](https://en.wikipedia.org/wiki/YCbCr), [Chroma subsampling](https://en.wikipedia.org/wiki/Chroma_subsampling), [JPEG](https://en.wikipedia.org/wiki/JPEG), [PSNR](https://en.wikipedia.org/wiki/Peak_signal-to-noise_ratio), [SSIM](https://en.wikipedia.org/wiki/Structural_similarity_index_measure) | Definitions and formulas |

## Papers

### Foundations

1. **(core)** Bayer, B. E. (1976). Color imaging array. US Patent 3,971,065.
2. **(core)** Wallace, G. K. (1992). The JPEG still picture compression standard. *IEEE Transactions on Consumer Electronics*, 38(1).
3. **(core)** Wang, Z., Bovik, A. C., Sheikh, H. R., and Simoncelli, E. P. (2004). Image quality assessment: from error visibility to structural similarity. *IEEE Transactions on Image Processing*, 13(4).
4. Ramanath, R., Snyder, W. E., Yoo, Y., and Drew, M. S. (2005). Color image processing pipeline. *IEEE Signal Processing Magazine*, 22(1).
5. Gunturk, B. K., Glotzbach, J., Altunbasak, Y., Schafer, R. W., and Mersereau, R. M. (2005). Demosaicking: color filter array interpolation. *IEEE Signal Processing Magazine*, 22(1).
6. Malvar, H. S., He, L.-W., and Cutler, R. (2004). High-quality linear interpolation for demosaicing of Bayer-patterned color images. *ICASSP*.
7. Sharma, G., Wu, W., and Dalal, E. N. (2005). The CIEDE2000 color-difference formula: implementation notes, supplementary test data, and mathematical observations. *Color Research and Application*, 30(1).
8. Gijsenij, A., Gevers, T., and van de Weijer, J. (2011). Computational color constancy: survey and experiments. *IEEE Transactions on Image Processing*, 20(9).
9. Karaimer, H. C., and Brown, M. S. (2016). A software platform for manipulating the camera imaging pipeline. *ECCV*.

### Image quality and deep networks

10. Dodge, S., and Karam, L. (2016). Understanding how image quality affects deep neural networks. *QoMEX*.
11. Hendrycks, D., and Dietterich, T. (2019). Benchmarking neural network robustness to common corruptions and perturbations. *ICLR*.
12. Afifi, M., and Brown, M. S. (2019). What else can fool deep learning? Addressing color constancy errors on deep neural network performance. *ICCV*.
13. Zhang, R., Isola, P., Efros, A. A., Shechtman, E., and Wang, O. (2018). The unreasonable effectiveness of deep features as a perceptual metric. *CVPR*.

### Uses in published research

14. **(core)** Reinhard, E., Ashikhmin, M., Gooch, B., and Shirley, P. (2001). Color transfer between images. *IEEE Computer Graphics and Applications*, 21(5).
15. **(core)** Macenko, M., Niethammer, M., Marron, J. S., et al. (2009). A method for normalizing histology slides for quantitative analysis. *IEEE ISBI*.
16. Vahadane, A., Peng, T., Sethi, A., et al. (2016). Structure-preserving color normalization and sparse stain separation for histological images. *IEEE Transactions on Medical Imaging*, 35(8).
17. **(core)** Tellez, D., Litjens, G., Bándi, P., et al. (2019). Quantifying the effects of data augmentation and stain color normalization in convolutional neural networks for computational pathology. *Medical Image Analysis*, 58.
18. **(core)** Rössler, A., Cozzolino, D., Verdoliva, L., Riess, C., Thies, J., and Nießner, M. (2019). FaceForensics++: learning to detect manipulated facial images. *ICCV*.
19. Wang, S.-Y., Wang, O., Zhang, R., Owens, A., and Efros, A. A. (2020). CNN-generated images are surprisingly easy to spot... for now. *CVPR*.
20. Lee, H., Kim, M., and Do, S. (2018). Practical window setting optimization for medical image deep learning. arXiv:1812.00572.

### What comes next

21. **(core)** Chen, C., Chen, Q., Xu, J., and Koltun, V. (2018). Learning to see in the dark. *CVPR*.
22. **(core)** Brooks, T., Mildenhall, B., Xue, T., Chen, J., Sharlet, D., and Barron, J. T. (2019). Unprocessing images for learned raw denoising. *CVPR*.
23. Gharbi, M., Chaurasia, G., Paris, S., and Durand, F. (2016). Deep joint demosaicking and denoising. *ACM Transactions on Graphics*, 35(6).
24. Hasinoff, S. W., Sharlet, D., Geiss, R., et al. (2016). Burst photography for high dynamic range and low-light imaging on mobile cameras. *ACM Transactions on Graphics*, 35(6).
25. Ignatov, A., Van Gool, L., and Timofte, R. (2020). Replacing mobile camera ISP with a single deep learning model. *CVPR Workshops*.
26. Ballé, J., Laparra, V., and Simoncelli, E. P. (2017). End-to-end optimized image compression. *ICLR*.

## Datasets for experiments on this topic

| Dataset | Use |
|---|---|
| Kodak Lossless True Color Image Suite, 24 images ([r0k.us/graphics/kodak](https://r0k.us/graphics/kodak/)) | Classic set for compression and colour experiments |
| MIT-Adobe FiveK (Bychkovsky et al., *CVPR* 2011), 5,000 RAW photos with five expert retouches | Camera pipelines, tone and colour |
| SIDD (Abdelhamed, Lin and Brown, *CVPR* 2018), smartphone noisy and clean pairs | Sensor noise, RAW and sRGB |
| CIFAR-10-C (Hendrycks and Dietterich, 2019), includes JPEG compression as a corruption | Robustness to compression |

## Code and tools

| Tool | Use |
|---|---|
| OpenCV, scikit-image, Pillow, imageio | Reading, writing and converting images |
| `colour` ([colour-science.org](https://www.colour-science.org/)) | Accurate colour science: colour spaces, colour difference (CIEDE2000) |
| `rawpy` | Reading camera RAW files (LibRaw) and running a basic pipeline |
| `pydicom` | Reading DICOM medical images; window centre and width tags |
| Kornia, `torchvision.transforms.v2` | Colour conversions and JPEG augmentation inside PyTorch |
| ExifTool, ImageMagick (`identify -verbose`) | Inspecting metadata, bit depth, colour space and estimated JPEG quality |

## Added while studying

| Date | Resource | Type | Note |
|---|---|---|---|
