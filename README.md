# 🖼️ Digital Image Processing (DIP) Lab Practicals

Welcome to the **Digital Image Processing (DIP) Lab** repository! This repository contains a comprehensive set of practical implementations covered during the DIP lab coursework. All algorithms, filters, transformations, and descriptors are implemented in **Python**, utilizing core scientific computing and computer vision libraries.

---

## 🛠️ Tech Stack & Dependencies

The scripts are implemented in **Python 3** and rely on the following primary libraries:
* **OpenCV (`opencv-python`)** - For image loading, color space conversions, basic mathematical operations, and visualization.
* **NumPy (`numpy`)** - For efficient matrix manipulations, array operations, and custom manual kernel convolutions.
* **Matplotlib (`matplotlib`)** - For plotting image histograms and displaying side-by-side comparisons of processing results.

To install the required packages, run:
```bash
pip install opencv-python numpy matplotlib
```

---

## 📂 Repository Structure & Lab Overview

The repository is structured into 8 lab folders, each focusing on key digital image processing concepts and applications.

| Lab Folder | Focus Area | Key Concepts / Implementations |
| :--- | :--- | :--- |
| **[lab1](./lab1)** | **Gray-Level Transformations** | Gray-level mapping, Image Negatives, Gamma (Power-Law) Correction, Logarithmic & Exponential Mapping, Intensity Slicing, Bit-plane Slicing, Histogram Plotting, and Contrast Stretching. |
| **[lab2](./lab2)** | **Spatial Filtering & Blending** | Manual 2D image convolution, Weighted Image Blending (addition), Mean Filter, Median Filter, and Weighted Mean Filter. |
| **[lab3](./lab3)** | **Color Conversion & Edge Detection** | Custom RGB-to-HSV conversion, Laplacian operator (second-derivative) sharpening, and Sobel operator edge detection. |
| **[Lab4](./Lab4)** | **Color Spaces & Frequency Domain** | Custom RGB-to-Grayscale conversion, RGB-to-HSI conversion, and 2D Fast Fourier Transform (FFT) magnitude spectrum visualization of geometric patterns. |
| **[Lab5](./Lab5)** | **Local Descriptors & Convolution** | Local Binary Patterns (LBP) operator implementation for texture representation and manual custom image convolution. |
| **[Lab6](./Lab6)** | **Morphology & SILTP** | Binary mathematical morphology (Erosion, Dilation, Opening, Closing) and Scale-Invariant Local Ternary Patterns (SILTP) descriptor. |
| **[Lab7](./Lab7)** | **Interpolation & Plate Detection** | Nearest-Neighbor Interpolation, Bilinear Interpolation, and an end-to-end Automated License Plate Detection pipeline. |
| **[Lab8](./Lab8)** | **Practical DIP Filters & Subtraction** | Image Subtraction (change detection), Histogram Equalization, Laplacian of Gaussian (LoG), Canny Edge Detection, and manual convolution filtering. |

---

## 🔬 Lab-by-Lab Details

### 🔹 Lab 1: Basic Gray-Level Transformations
* **[prog1.py](./lab1/prog1.py)**: Gray-level mapping functions (e.g., $g(x,y) = f(x,y) + 10$ and $g(x,y) = 0.5 \cdot f(x,y) + 20$).
* **[prog2.py](./lab1/prog2.py)**: Digital image negative transformation ($s = L - 1 - r$).
* **[prog3.py](./lab1/prog3.py)**: Power-law (Gamma) transformations ($s = c \cdot r^\gamma$) showing the effect of $\gamma < 1$, $\gamma > 1$, and $\gamma = 1$.
* **[prog4.py](./lab1/prog4.py)**: Logarithmic transformation ($s = c \cdot \log(1 + r)$) to expand dark pixel ranges.
* **[prog5.py](./lab1/prog5.py)**: Exponential mapping transformation ($s = c \cdot (e^r - 1)$) to expand bright pixel ranges.
* **[prog6.py](./lab1/prog6.py)**: Intensity-level slicing (without background preservation) to highlight target intensity ranges.
* **[prog7.py](./lab1/prog7.py)**: Bit-plane slicing showing the 8 individual bit planes and reconstruction using only planes 5 to 8.
* **[prog8.py](./lab1/prog8.py)**: Custom histogram graph generation using `np.bincount` and `matplotlib.pyplot`.
* **[prog9.py](./lab1/prog9.py)**: Contrast/Histogram stretching implementation to expand the dynamic range of an image.

### 🔹 Lab 2: Spatial Filtering
* **[prog1.py](./lab2/prog1.py)**: Manual 2D convolution algorithm from scratch using nested loops.
* **[prog2.py](./lab2/prog2.py)**: Image blending (weighted addition of two images).
* **[prog3.py](./lab2/prog3.py)**: Manual median filter implementation using a sliding window for salt-and-pepper noise reduction.
* **[prog4.py](./lab2/prog4.py)**: Manual mean filter (average blur) utilizing a uniform neighborhood weight.
* **[prog5.py](./lab2/prog5.py)**: Manual weighted mean filter prioritizing the center pixel value.

### 🔹 Lab 3: Spatial Filtering & Color Models
* **[prog1.py](./lab3/prog1.py)**: Weighted mean filter implementation.
* **[prog2.py](./lab3/prog2.py)**: Custom RGB-to-HSV color space converter.
* **[prog3.py](./lab3/prog3.py)**: Image sharpening using Second Derivative (Laplacian) masks ($3 \times 3$ neighbor and 8-neighbor).
* **[prog4.py](./lab3/prog4.py)**: Sobel edge detection operator mapping horizontal and vertical gradients.

### 🔹 Lab 4: Advanced Color Spaces & Frequency Domain
* **[prog1.py](./Lab4/prog1.py)**: Custom weighted RGB-to-Grayscale conversion.
* **[prog2.py](./Lab4/prog2.py)**: Custom RGB-to-HSI (Hue, Saturation, Intensity) color converter.
* **[prog3.py](./Lab4/prog3.py)**: Fourier Transform (DFT/FFT) magnitude and phase spectrum visualization of geometric patterns (circles, rectangles).

### 🔹 Lab 5: Local Features & Descriptors
* **[prog1.py](./Lab5/prog1.py)**: Manual implementation of the **Local Binary Pattern (LBP)** descriptor for texture classification.
* **[prog2.py](./Lab5/prog2.py)**: Manual image convolution and edge filter helper.

### 🔹 Lab 6: Morphological Image Processing & SILTP
* **[prog1.py](./Lab6/prog1.py)**: Fundamental morphological operations: Erosion, Dilation, Opening, and Closing.
* **[prog2.py](./Lab6/prog2.py)**: **Scale-Invariant Local Ternary Patterns (SILTP)** implementation for robust texture analysis under varying illumination.

### 🔹 Lab 7: Image Interpolation & Case Study
* **[prog1.py](./Lab7/prog1.py)**: Manual Nearest-Neighbor interpolation for image resizing.
* **[prog2.py](./Lab7/prog2.py)**: Manual Bilinear interpolation for smooth image resizing.
* **[prog3.py](./Lab7/prog3.py)**: End-to-end practical application: **Automated License Plate Localization** utilizing grayscale conversion, histogram equalization, Gaussian blurring, Unsharp sharpening, Canny edge detection, morphological dilation, and contour filtering.

### 🔹 Lab 8: Image Subtraction, Equalization, and LoG
* **[prog1.py](./Lab8/prog1.py)**: Manual convolution for edge detection.
* **[prog2.py](./Lab8/prog2.py)**: Manual convolution for image smoothing.
* **[prog3.py](./Lab8/prog3.py)**: Image subtraction (absolute difference) for motion/change detection.
* **[prog4.py](./Lab8/prog4.py)**: Histogram Equalization implementation to improve contrast in low-contrast images.
* **[prog5.py](./Lab8/prog5.py)**: Laplacian of Gaussian (LoG) and Canny edge detection implementation.

---

## 🚀 How to Run the Scripts

1. Clone or download the repository to your local system.
2. Ensure you have the required dependencies installed.
3. Choose any program (e.g., `lab1/prog1.py`) and execute it using Python:
   ```bash
   python lab1/prog1.py
   ```
> [!NOTE]
> Some scripts have hardcoded absolute file paths pointing to input test images. If you run them locally, make sure to update the file path in `cv2.imread()` to point to the correct test images inside the respective `Input Images` or local folder.
