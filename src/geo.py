import numpy as np


def ecef_to_geodetic(x, y, z):
    """
    Convert ECEF -> Lat/Lon/Height
    WGS84
    """

    a = 6378137.0
    e2 = 6.69437999014e-3

    lon = np.arctan2(y, x)

    p = np.sqrt(x**2 + y**2)

    lat = np.arctan2(
        z,
        p * (1 - e2)
    )

    for _ in range(10):

        N = a / np.sqrt(
            1 - e2 * np.sin(lat)**2
        )

        h = p / np.cos(lat) - N

        lat_new = np.arctan2(
            z,
            p * (
                1
                - e2 * N / (N + h)
            )
        )

        if abs(lat_new - lat) < 1e-12:
            break

        lat = lat_new

    lat_deg = np.degrees(lat)
    lon_deg = np.degrees(lon)

    return lat_deg, lon_deg, h