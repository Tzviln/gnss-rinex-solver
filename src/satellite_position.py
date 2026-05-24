import numpy as np

MU = 3.986005e14
OMEGA_E = 7.2921151467e-5


def solve_kepler(M, e, tol=1e-12):
    """
    Solve Kepler equation:
    E = M + e*sin(E)
    """

    E = M

    for _ in range(50):
        E_new = M + e * np.sin(E)

        if abs(E_new - E) < tol:
            break

        E = E_new

    return E


def compute_satellite_position(eph, t):
    """
    Compute satellite ECEF position from broadcast ephemeris.

    Parameters:
        eph: ephemeris dictionary
        t: GPS time in seconds

    Returns:
        np.array([X, Y, Z]) in meters
    """

    # =====================
    # Time from ephemeris reference
    # =====================
    tk = t - eph["toe"]

    if tk > 302400:
        tk -= 604800
    elif tk < -302400:
        tk += 604800

    # =====================
    # Semi-major axis
    # =====================
    A = eph["sqrtA"] ** 2

    # =====================
    # Mean motion
    # =====================
    n0 = np.sqrt(MU / A**3)
    n = n0 + eph["delta_n"]

    # =====================
    # Mean anomaly
    # =====================
    M = eph["M0"] + n * tk

    # =====================
    # Solve Kepler equation
    # =====================
    E = solve_kepler(M, eph["e"])

    # =====================
    # True anomaly
    # =====================
    v = np.arctan2(
        np.sqrt(1 - eph["e"]**2) * np.sin(E),
        np.cos(E) - eph["e"]
    )

    # Argument of latitude
    phi = v + eph["omega"]

    # =====================
    # Harmonic corrections
    # =====================
    du = (
        eph["Cus"] * np.sin(2 * phi)
        + eph["Cuc"] * np.cos(2 * phi)
    )

    dr = (
        eph["Crs"] * np.sin(2 * phi)
        + eph["Crc"] * np.cos(2 * phi)
    )

    di = (
        eph["Cis"] * np.sin(2 * phi)
        + eph["Cic"] * np.cos(2 * phi)
    )

    u = phi + du
    r = A * (1 - eph["e"] * np.cos(E)) + dr
    i = eph["i0"] + di + eph["idot"] * tk

    # =====================
    # Orbital plane
    # =====================
    x_prime = r * np.cos(u)
    y_prime = r * np.sin(u)

    # =====================
    # Longitude of ascending node
    # =====================
    Omega = (
        eph["Omega0"]
        + (eph["Omega_dot"] - OMEGA_E) * tk
        - OMEGA_E * eph["toe"]
    )

    # =====================
    # Convert to ECEF
    # =====================
    X = (
        x_prime * np.cos(Omega)
        - y_prime * np.cos(i) * np.sin(Omega)
    )

    Y = (
        x_prime * np.sin(Omega)
        + y_prime * np.cos(i) * np.cos(Omega)
    )

    Z = y_prime * np.sin(i)

    return np.array([X, Y, Z])