def get_congestion_level(
    vehicle_count
):

    if vehicle_count < 10:
        return "Low"

    elif vehicle_count < 25:
        return "Medium"

    elif vehicle_count < 40:
        return "High"

    return "Critical"