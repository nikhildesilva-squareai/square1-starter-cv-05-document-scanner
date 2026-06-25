"""Contract tests — fail against the starter stubs; make them pass.

numpy + Pillow + stdlib only, with tiny in-test data — no OpenCV, no reading the
big dataset. These define the contract for the three core pieces.
"""
import numpy as np
from PIL import Image

from scanner import load_image_and_corners, order_corners, four_point_transform


def test_load_image_and_corners(tmp_path):
    """Loads a frame as a 2-D grayscale array + its (4,2) corners from labels.csv."""
    img_dir = tmp_path / "images"
    img_dir.mkdir()
    Image.fromarray(np.zeros((160, 160), dtype=np.uint8), mode="L").save(img_dir / "x.png")
    csv = tmp_path / "labels.csv"
    csv.write_text(
        'image,corners,out_w,out_h\n'
        'x.png,"[[10, 12], [40, 11], [42, 50], [9, 48]]",120,160\n'
    )
    gray, corners = load_image_and_corners(str(img_dir / "x.png"), str(csv))
    assert np.asarray(gray).ndim == 2                      # grayscale, not RGB
    assert np.asarray(corners).shape == (4, 2)
    assert list(np.asarray(corners)[0]) == [10, 12]        # first corner is TL


def test_order_corners():
    """Any ordering of 4 points comes back as TL, TR, BR, BL."""
    scrambled = [[42, 50], [10, 12], [9, 48], [40, 11]]    # BR, TL, BL, TR
    out = np.asarray(order_corners(scrambled))
    assert out.shape == (4, 2)
    expected = np.array([[10, 12], [40, 11], [42, 50], [9, 48]])  # TL,TR,BR,BL
    assert np.allclose(out, expected)


def test_four_point_transform_shape():
    """The warp returns a top-down image of exactly (out_h, out_w)."""
    gray = np.zeros((160, 160), dtype=np.uint8)
    gray[20:120, 30:110] = 255
    corners = [[30, 20], [110, 20], [110, 120], [30, 120]]
    out = four_point_transform(gray, corners, out_w=64, out_h=96)
    assert np.asarray(out).shape == (96, 64)
