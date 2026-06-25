"""
Document detection: load a frame, compute an edge/gradient response, and find
the largest 4-point quad (the page). Keep the core numpy/Pillow only — no cv2 in
here (OpenCV is a stretch goal). Tests define the contract.
"""
from __future__ import annotations

import numpy as np


def load_image_and_corners(image_path: str, labels_csv: str) -> tuple:
    """Load one photo as a 2-D grayscale numpy array, plus its ground-truth corners.

    TODO:
      - open `image_path` and return it as a float/uint 2-D array (grayscale)
      - look up the matching row in `labels_csv` (match on the file name)
      - parse the `corners` JSON into a (4, 2) numpy array ordered TL,TR,BR,BL
    Return (gray, corners) where `gray` is 2-D and `corners` has shape (4, 2).
    """
    raise NotImplementedError("Implement load_image_and_corners")


def edge_response(gray: np.ndarray) -> np.ndarray:
    """Gradient magnitude of the image (a Sobel response is enough).

    TODO: convolve with Sobel-x and Sobel-y kernels (numpy) and return the
    gradient magnitude sqrt(gx**2 + gy**2) as a 2-D array the same shape as `gray`.
    """
    raise NotImplementedError("Implement edge_response")


def find_document_quad(gray: np.ndarray) -> np.ndarray:
    """Find the document's 4 corners from the pixels (the detection step).

    TODO: from the edge response / bright page region, recover the largest
    4-point quadrilateral and return its corners as a (4, 2) numpy array.
    (Order them with geometry.order_corners before warping.)
    """
    raise NotImplementedError("Implement find_document_quad")
