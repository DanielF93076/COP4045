"""Homework 4, Problem 3: fade a color image to black and white and back.

Daniel Farafonov
"""

from typing import Iterator

import matplotlib.animation as animation
import matplotlib.pyplot as plt
import numpy as np


def image_load(filename: str) -> np.ndarray:
    """Loads an image file into an ndarray."""
    return plt.imread(filename)


def convert_bw(img: np.ndarray) -> np.ndarray:
    """Returns the B/W version of img, with the same shape and dtype."""
    gray = img.mean(axis=2).astype(np.uint8)
    return gray[:, :, np.newaxis] * np.ones(3, dtype=np.uint8)


def image_gen(filename: str, steps: int = 30) -> Iterator[np.ndarray]:
    """Yields images fading from the color image to its B/W version and back."""
    img1 = image_load(filename)
    img2 = convert_bw(img1)
    svalues = np.hstack([np.linspace(0.0, 1.0, steps),
                         np.linspace(1.0, 0.0, steps)])
    images = [np.uint8(img1 * (1.0 - s) + img2 * s) for s in svalues]
    while True:
        for img in images:
            yield img


def main() -> None:
    """Animates the transition from a color image to B/W and back."""
    filename = 'florida-keys-800-480.jpg'
    fig = plt.figure()
    im = plt.imshow(image_load(filename), interpolation='none', animated=True)
    imggen = image_gen(filename, steps=30)

    def updatefig(*args):
        im.set_array(next(imggen))
        return (im,)

    ani = animation.FuncAnimation(fig, updatefig, interval=60, blit=False)
    plt.title('Image transformation to B/W')
    plt.show()


if __name__ == '__main__':
    main()
