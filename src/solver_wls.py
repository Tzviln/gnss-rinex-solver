import numpy as np
from src.elevation import (
    compute_elevation
)

C = 299792458.0


def solve_position_wls(
    sat_positions,
    pseudoranges,
    max_iter=10
):
    """
    Weighted Least Squares GNSS solution.

    Returns:
        [x, y, z, dt]
    """

    # initial guess
    x = np.array([0.0, 0.0, 0.0, 0.0])

    for _ in range(max_iter):

        H = []
        residuals = []
        weights = []
        rx, ry, rz, dt = x

        rec_pos = np.array([rx, ry, rz])

        for sat_pos, rho in zip(
            sat_positions,
            pseudoranges
        ):

            if rho is None:
                continue

            diff = sat_pos - rec_pos

            geometric_range = np.linalg.norm(diff)

            predicted = (
                geometric_range
                + C * dt
            )

            residual = rho - predicted

            ux = -diff[0] / geometric_range
            uy = -diff[1] / geometric_range
            uz = -diff[2] / geometric_range

            H.append([
                ux,
                uy,
                uz,
                C
            ])

            residuals.append(residual)
            elevation = compute_elevation(
                rec_pos,
                sat_pos
            )

            weight = np.sin(
                np.radians(
                    elevation
                )
            ) ** 2

            weights.append(
                max(weight, 0.01)
            )

        H = np.array(H)
        residuals = np.array(residuals)

        W = np.diag(weights)

        dx = np.linalg.inv(
            H.T @ W @ H
        ) @ (
                     H.T
                     @ W
                     @ residuals
             )

        x += dx

        # convergence
        if np.linalg.norm(dx[:3]) < 1e-3:
            break

    return x