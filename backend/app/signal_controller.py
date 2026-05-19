def calculate_green_signal_time(
    density,
    emergency=False
):

    if emergency:
        return 90

    if density == "Critical":
        return 80

    elif density == "High":
        return 60

    elif density == "Medium":
        return 40

    return 20