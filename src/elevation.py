import numpy as np


def compute_elevation(
    receiver_pos,
    satellite_pos
):
    """
    Compute satellite elevation angle.
    Returns degrees.
    """

    x, y, z = receiver_pos

    # Receiver geodetic
    lon = np.arctan2(y, x)

    p = np.sqrt(x**2 + y**2)

    lat = np.arctan2(
        z,
        p
    )

    # ENU matrix
    R = np.array([
        [
            -np.sin(lon),
            np.cos(lon),
            0
        ],
        [
            -np.sin(lat)
            * np.cos(lon),

            -np.sin(lat)
            * np.sin(lon),

            np.cos(lat)
        ],
        [
            np.cos(lat)
            * np.cos(lon),

            np.cos(lat)
            * np.sin(lon),

            np.sin(lat)
        ]
    ])

    los = (
        satellite_pos
        - receiver_pos
    )

    enu = R @ los

    east, north, up = enu

    elevation = np.arctan2(
        up,
        np.sqrt(
            east**2
            + north**2
        )
    )

    return np.degrees(
        elevation
    )