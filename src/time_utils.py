from datetime import datetime, timezone

GPS_EPOCH = datetime(
    1980, 1, 6,
    tzinfo=timezone.utc
)


def datetime_to_gps_tow(dt):
    """
    Convert datetime to GPS Time Of Week.
    """

    dt = dt.replace(
        tzinfo=timezone.utc
    )

    delta = dt - GPS_EPOCH

    total_seconds = delta.total_seconds()

    gps_week = int(
        total_seconds // 604800
    )

    tow = (
        total_seconds
        - gps_week * 604800
    )

    return tow