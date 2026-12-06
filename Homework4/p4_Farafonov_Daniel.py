"""Homework 4, Problem 4: miniature (tilt-shift) effect.

Daniel Farafonov
"""

from typing import Sequence

import numpy as np

from image_blur import fmt_save_filename, image_load, image_save, img_blur


def img_miniature(img: np.ndarray, kernel_sizes: Sequence[int]) -> np.ndarray:
    """Returns img with each horizontal slice, top to bottom, blurred by its kernel size."""
    height, width, _ = img.shape
    slices = len(kernel_sizes)
    pad = max(kernel_sizes) // 2
    padded = np.pad(img, ((pad, pad), (pad, pad), (0, 0)), mode='edge')
    result = img.copy()
    for i, size in enumerate(kernel_sizes):
        if size > 1:
            top = pad + i * height // slices
            bottom = pad + (i + 1) * height // slices
            blurred = img_blur(padded, np.ones((size, size)))
            result[top - pad:bottom - pad] = blurred[top:bottom, pad:pad + width]
    return result


def main() -> None:
    """Applies the miniature effect to a photo and saves the result."""
    filename = 'Grand_Teton-800-480.jpg'
    img = image_load(filename)
    miniature = img_miniature(img, (31, 21, 11, 5, 3, 1, 1, 1, 3, 5, 11, 21))
    saved_filename = fmt_save_filename(filename, 'miniature')
    image_save(saved_filename, miniature)
    print('Saved the miniature photo to', saved_filename)


if __name__ == '__main__':
    main()
