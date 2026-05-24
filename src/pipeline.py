from src.satellite_position import (
    compute_satellite_position
)

from src.satellite_clock import (
    satellite_clock_correction
)

from src.solver_wls import (
    solve_position_wls
)

from src.time_utils import (
    datetime_to_gps_tow
)

from src.geo import (
    ecef_to_geodetic
)
from src.earth_rotation import (
    apply_earth_rotation
)
import numpy as np
from src.elevation import (
    compute_elevation
)

C = 299792458.0


def solve_epoch(
    epoch,
    nav
):
    """
    Solve one GNSS epoch.
    """

    sat_positions = []
    pseudoranges = []

    t = datetime_to_gps_tow(
        epoch["time"]
    )

    for sat in epoch["satellites"]:

        prn = sat["prn"]

        # GPS only for now
        if not prn.startswith("G"):
            continue

        rho = sat["pseudorange"]

        if rho is None:
            continue

        if prn not in nav:
            continue

        eph = nav[prn]

        sat_pos = compute_satellite_position(
            eph,
            t
        )
        sat_pos = apply_earth_rotation(
            sat_pos,
            rho
        )

        dt_sat = satellite_clock_correction(
            eph,
            t
        )
        # Elevation mask
        if len(sat_positions) >= 1:

            approx_receiver = np.array([
                4175000,
                2867000,
                3023000
            ])

            elevation = compute_elevation(
                approx_receiver,
                sat_pos
            )

            if elevation < 15:
                continue

        corrected_rho = (
            rho
            + C * dt_sat
        )

        sat_positions.append(
            sat_pos
        )

        pseudoranges.append(
            corrected_rho
        )

    # Need at least 4 satellites
    if len(sat_positions) < 4:
        return None

    solution = solve_position_wls(
        sat_positions,
        pseudoranges
    )

    lat, lon, h = ecef_to_geodetic(
        solution[0],
        solution[1],
        solution[2]
    )

    return {
        "time": epoch["time"],
        "lat": lat,
        "lon": lon,
        "height": h,
        "x": solution[0],
        "y": solution[1],
        "z": solution[2],
        "clock_bias": solution[3],
        "num_sats": len(
            sat_positions
        )
    }


def solve_all_epochs(
    epochs,
    nav
):
    """
    Solve full trajectory.
    """

    results = []

    total = len(epochs)

    for i, epoch in enumerate(epochs):

        if i % 100 == 0:
            print(
                f"{i}/{total}"
            )

        sol = solve_epoch(
            epoch,
            nav
        )

        if sol is not None:
            results.append(sol)

    return results
