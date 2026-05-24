def rinex_float(x):
    """
    Convert RINEX D notation to float
    """
    return float(
        x.replace("D", "E")
    )


def parse_rinex_nav(filepath):
    """
    Parse RINEX NAV file.
    GPS only.
    """

    nav = {}

    with open(
        filepath,
        "r",
        encoding="utf-8",
        errors="ignore"
    ) as f:

        lines = f.readlines()

    # Skip header
    i = 0

    while "END OF HEADER" not in lines[i]:
        i += 1

    i += 1

    while i < len(lines):

        line = lines[i]

        # GPS only
        if not line.startswith("G"):
            i += 1
            continue

        try:

            prn = line[:3].strip()

            # 8-line GPS block
            l1 = lines[i]
            l2 = lines[i + 1]
            l3 = lines[i + 2]
            l4 = lines[i + 3]
            l5 = lines[i + 4]
            l6 = lines[i + 5]

            # Clock
            af0 = rinex_float(l1[23:42])
            af1 = rinex_float(l1[42:61])
            af2 = rinex_float(l1[61:80])

            # Orbit
            Crs = rinex_float(l2[23:42])
            delta_n = rinex_float(l2[42:61])
            M0 = rinex_float(l2[61:80])

            Cuc = rinex_float(l3[4:23])
            e = rinex_float(l3[23:42])
            Cus = rinex_float(l3[42:61])
            sqrtA = rinex_float(l3[61:80])

            toe = rinex_float(l4[4:23])

            Cic = rinex_float(l4[23:42])
            Omega0 = rinex_float(l4[42:61])
            Cis = rinex_float(l4[61:80])

            i0 = rinex_float(l5[4:23])
            Crc = rinex_float(l5[23:42])
            omega = rinex_float(l5[42:61])
            Omega_dot = rinex_float(l5[61:80])

            idot = rinex_float(l6[4:23])

            eph = {
                "toe": toe,
                "sqrtA": sqrtA,
                "delta_n": delta_n,
                "M0": M0,
                "e": e,
                "omega": omega,
                "Cus": Cus,
                "Cuc": Cuc,
                "Crs": Crs,
                "Crc": Crc,
                "Cis": Cis,
                "Cic": Cic,
                "i0": i0,
                "idot": idot,
                "Omega0": Omega0,
                "Omega_dot": Omega_dot,
                "af0": af0,
                "af1": af1,
                "af2": af2
            }

            # Keep latest ephemeris
            nav[prn] = eph

            i += 8

        except Exception:
            i += 1

    return nav