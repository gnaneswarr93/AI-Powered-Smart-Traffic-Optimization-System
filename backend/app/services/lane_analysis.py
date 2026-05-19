def analyze_lanes(
    detected_vehicles,
    frame_width
):

    left_lane = 0
    center_lane = 0
    right_lane = 0

    for vehicle in detected_vehicles:

        x1 = vehicle["bbox"][0]

        if x1 < frame_width / 3:

            left_lane += 1

        elif x1 < (
            2 * frame_width / 3
        ):

            center_lane += 1

        else:

            right_lane += 1

    return {
        "left_lane": left_lane,
        "center_lane": center_lane,
        "right_lane": right_lane
    }