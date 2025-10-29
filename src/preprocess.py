import cv2
import numpy as np
from matplotlib import pyplot as plt


def preprocess_image(path, debug=False, sharpen=False):
    """Read and clean up the W-2 image for OCR."""
    img = cv2.imread(path)

    # Convert to grayscale
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    # Apply some blur to reduce noise (skipped, making image bad)
    #blur = cv2.GaussianBlur(gray, (3, 3), 0)

    #Sharpen image
    if sharpen:
        kernel = np.array([[0, -1, 0],
                           [-1, 5, -1],
                           [0, -1, 0]])
        processed = cv2.filter2D(gray, -1, kernel)
        cv2.imwrite("data/debug/sharpened.png", processed)
    else:
        processed = gray


    # Apply adaptive thresholding to enhance text contrast
    thresh = cv2.adaptiveThreshold(
        processed,  255,
        cv2.ADAPTIVE_THRESH_GAUSSIAN_C,
        cv2.THRESH_BINARY,
        35, 15
    )

    if debug:
        # Display original image
        print(img.shape, img.dtype)
        cv2.imwrite('data/debug/original.png', img)

        # Display each processing step for inspection
        print(gray.shape, gray.dtype)
        cv2.imwrite('data/debug/gray.png', gray)

        """print(blur.shape, blur.dtype)
        cv2.imwrite('data/debug/blur.png', blur)"""

        print(thresh.shape, thresh.dtype)
        cv2.imwrite('data/debug/threshold.png', thresh)

    return thresh


def preprocess_image_simple(path, debug=False, scale_factor=4):
    """
    Minimal preprocessing for small text images.
    1. Load original image
    2. Convert to grayscale
    3. Resize slightly to help OCR
    Saves each step for inspection.
    """

    # Load original
    img = cv2.imread(path)
    cv2.imwrite("data/debug/1original.png", img)

    # Convert to grayscale
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    cv2.imwrite("data/debug/2gray.png", gray)

    # Resize to make text larger for OCR
    if scale_factor != 1.0:
        height, width = gray.shape
        new_size = (int(width*scale_factor), int(height*scale_factor))
        gray_resized = cv2.resize(gray, new_size, interpolation=cv2.INTER_LINEAR)
        cv2.imwrite("data/debug/3resized.png", gray_resized)
    else:
        gray_resized = gray

    return gray_resized
