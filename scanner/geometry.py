"""
Geometry: order the 4 corners, solve the homography, warp the page flat, and
score (corner error + IoU). numpy only — the homography is solvable with
numpy.linalg. Tests define the contract for order_corners + four_point_transform.
"""
from __future__ import annotations

import numpy as np


def order_corners(pts) -> np.ndarray:
    """Order 4 points into a canonical TL, TR, BR, BL order.

    TODO: given 4 (x, y) points in any order, return a (4, 2) numpy array as
    [top-left, top-right, bottom-right, bottom-left]. (Hint: top-left has the
    smallest x+y, bottom-right the largest; top-right the smallest y-x, etc.)
    """
    raise NotImplementedError("Implement order_corners")


def four_point_transform(gray: np.ndarray, corners, out_w: int, out_h: int) -> np.ndarray:
    """Warp the quad given by `corners` to a top-down out_h x out_w image.

    TODO:
      - order `corners` TL,TR,BR,BL
      - solve the 3x3 homography mapping them to the rectangle
        (0,0),(out_w-1,0),(out_w-1,out_h-1),(0,out_h-1)  -- numpy.linalg
      - sample the source pixels to build the output (nearest is fine)
    Return a 2-D array of shape (out_h, out_w).
    """
    raise NotImplementedError("Implement four_point_transform")


def corner_error(detected, truth) -> float:
    """Mean Euclidean distance (px) between detected and true corners.

    Order both TL,TR,BR,BL first, then average the 4 corner distances.
    """
    raise NotImplementedError("Implement corner_error")


def quad_iou(a, b, n: int = 200) -> float:
    """Intersection-over-union of two quads (rasterise both and compare)."""
    raise NotImplementedError("Implement quad_iou")
