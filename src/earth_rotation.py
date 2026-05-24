import numpy as np

OMEGA_E = 7.2921151467e-5
C = 299792458.0


def apply_earth_rotation(
    sat_pos,
    pseudorange
):
    """
    Sagnac correction:
    rotate satellite position
    during signal flight time.
    """

    tau = pseudorange / C

    theta = OMEGA_E * tau

    rotation_matrix = np.array([
        [np.cos(theta), np.sin(theta), 0],
        [-np.sin(theta), np.cos(theta), 0],
        [0, 0, 1]
    ])

    corrected_sat_pos = (
        rotation_matrix @ sat_pos
    )

    return corrected_sat_pos