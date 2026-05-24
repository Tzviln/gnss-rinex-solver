import csv


def export_csv(
    results,
    filepath
):
    """
    Export trajectory to CSV.
    """

    with open(
        filepath,
        "w",
        newline=""
    ) as f:

        writer = csv.writer(f)

        writer.writerow([
            "time",
            "latitude",
            "longitude",
            "height",
            "x",
            "y",
            "z",
            "clock_bias",
            "num_sats"
        ])

        for row in results:

            writer.writerow([
                row["time"],
                row["lat"],
                row["lon"],
                row["height"],
                row["x"],
                row["y"],
                row["z"],
                row["clock_bias"],
                row["num_sats"]
            ])
def export_kml(
    results,
    filepath
):
    """
    Export KML trajectory.
    """

    with open(
        filepath,
        "w",
        encoding="utf-8"
    ) as f:

        f.write(
            '<?xml version="1.0" encoding="UTF-8"?>\n'
        )

        f.write(
            '<kml xmlns="http://www.opengis.net/kml/2.2">\n'
        )

        f.write("<Document>\n")

        f.write("<Placemark>\n")
        f.write("<LineString>\n")
        f.write("<coordinates>\n")

        for row in results:

            f.write(
                f'{row["lon"]},'
                f'{row["lat"]},'
                f'{row["height"]}\n'
            )

        f.write("</coordinates>\n")
        f.write("</LineString>\n")
        f.write("</Placemark>\n")

        f.write("</Document>\n")
        f.write("</kml>\n")