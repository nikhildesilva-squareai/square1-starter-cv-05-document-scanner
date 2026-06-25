"""CLI:  python -m scanner.cli dataset/images/doc_0000.png

Detects the page, warps it flat, and prints the corner error + IoU vs the
ground truth in labels.csv.
"""
import argparse

from .detect import load_image_and_corners, find_document_quad
from .geometry import four_point_transform, corner_error, quad_iou


def main() -> None:
    ap = argparse.ArgumentParser(description="Flatten a document photo into a top-down scan.")
    ap.add_argument("image", help="Path to a photo in dataset/images/")
    ap.add_argument("--labels", default="dataset/labels.csv", help="Path to labels.csv")
    ap.add_argument("--out-w", type=int, default=120)
    ap.add_argument("--out-h", type=int, default=160)
    args = ap.parse_args()

    gray, truth = load_image_and_corners(args.image, args.labels)
    detected = find_document_quad(gray)

    scan = four_point_transform(gray, detected, args.out_w, args.out_h)
    print("Scanned page shape:", scan.shape)
    print(f"Mean corner error : {corner_error(detected, truth):.2f} px")
    print(f"Quad IoU          : {quad_iou(detected, truth):.3f}")
    # TODO: save `scan` next to the input as <name>_scan.png for a before/after.


if __name__ == "__main__":
    main()
