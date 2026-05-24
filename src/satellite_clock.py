C = 299792458.0


def satellite_clock_correction(
    eph,
    t
):
    """
    Satellite clock correction.

    Returns:
        dt_sat [seconds]
    """

    tk = t - eph["toe"]

    dt_sat = (
        eph["af0"]
        + eph["af1"] * tk
        + eph["af2"] * tk**2
    )

    return dt_sat