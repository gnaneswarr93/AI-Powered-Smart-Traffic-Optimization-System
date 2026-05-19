def detect_emergency_vehicle(
    detected_vehicles
):

    emergency_keywords = [
        "ambulance",
        "fire truck",
        "police"
    ]

    for vehicle in detected_vehicles:

        vehicle_type = (
            vehicle["type"]
            .lower()
        )

        for keyword in emergency_keywords:

            if keyword in vehicle_type:

                return True

    return False