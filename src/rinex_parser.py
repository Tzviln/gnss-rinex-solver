from datetime import datetime

def parse_rinex_obs(filepath):
    """
    Parse RINEX OBS file (version 3/4 style with '>' epochs)

    Returns:
        epochs = [
            {
                "time": datetime,
                "satellites": [
                    {
                        "prn": str,
                        "pseudorange": float,
                        "doppler": float
                    }
                ]
            }
        ]
    """

    with open(filepath, 'r') as f:
        lines = f.readlines()

    # =====================
    # HEADER
    # =====================
    obs_types = {}
    header_end = 0

    for i, line in enumerate(lines):
        if "SYS / # / OBS TYPES" in line:
            system = line[0]
            types = line[7:60].split()
            obs_types[system] = types

        if "END OF HEADER" in line:
            header_end = i + 1
            break

    # =====================
    # DATA
    # =====================
    epochs = []
    i = header_end

    while i < len(lines):
        line = lines[i]

        if line.startswith(">"):
            parts = line.split()

            year = int(parts[1])
            month = int(parts[2])
            day = int(parts[3])
            hour = int(parts[4])
            minute = int(parts[5])
            second = float(parts[6])
            num_sats = int(parts[8])

            timestamp = datetime(
                year, month, day,
                hour, minute, int(second)
            )

            epoch = {
                "time": timestamp,
                "satellites": []
            }

            i += 1

            # satellites
            for _ in range(num_sats):
                sat_line = lines[i]

                prn = sat_line[0:3].strip()
                system = prn[0]

                if system not in obs_types:
                    i += 1
                    continue

                values = []

                # כל מדידה 16 תווים
                for j in range(0, len(sat_line[3:]), 16):
                    field = sat_line[3 + j:3 + j + 14].strip()
                    if field:
                        try:
                            values.append(float(field))
                        except:
                            values.append(None)
                    else:
                        values.append(None)

                obs_map = dict(zip(obs_types[system], values))

                sat_data = {
                    "prn": prn,
                    "pseudorange": obs_map.get("C1C") or obs_map.get("C1W"),
                    "doppler": obs_map.get("D1C")
                }

                epoch["satellites"].append(sat_data)

                i += 1

            epochs.append(epoch)

        else:
            i += 1

    return epochs