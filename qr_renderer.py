"""Render a binary QR matrix as a PNG image."""

from io import BytesIO

import numpy as np
from matplotlib.image import imsave


def render_qr(matrix: np.ndarray) -> bytes:
    """Convert a Version 1 QR matrix into PNG bytes."""

    matrix = np.asarray(matrix)

    if matrix.shape != (21, 21):
        raise ValueError("Expected a 21 x 21 QR matrix.")

    if not np.isin(matrix, [0, 1]).all():
        raise ValueError("The QR matrix must contain only 0 and 1.")

    # Add a four-module white quiet zone.
    bordered = np.pad(
        matrix,
        pad_width=4,
        mode="constant",
        constant_values=0
    )

    # Enlarge each module without interpolation.
    pixels = np.repeat(
        np.repeat(bordered, 12, axis=0),
        12,
        axis=1
    )

    # Generate the PNG image in memory.
    with BytesIO() as buffer:
        imsave(
            buffer,
            pixels,
            cmap="gray_r",
            vmin=0,
            vmax=1,
            format="png"
        )

        return buffer.getvalue()