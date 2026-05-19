from fastapi import APIRouter

from app.detector import (
    detect_vehicles
)

from app.signal_controller import (
    calculate_green_signal_time
)

from app.services.congestion import (
    get_congestion_level
)

from app.services.lane_analysis import (
    analyze_lanes
)

from app.services.emergency import (
    detect_emergency_vehicle
)

from app.websocket_manager import (
    manager
)

import cv2

router = APIRouter()

video_path = r"C:\Users\Gopinath Reddey\OneDrive\Documents\GitHub\AI Smart Traffic Optimization System Codebase\backend\videos\traffic.mp4"

cap = cv2.VideoCapture(video_path)

latest_results = {}

@router.get("/stats")

async def get_traffic_stats():

    global latest_results

    success, frame = cap.read()

    if success:

        frame_height, frame_width, _ = (
            frame.shape
        )

        (
            processed_frame,
            count,
            vehicle_stats,
            vehicles
        ) = detect_vehicles(frame)

        density = (
            get_congestion_level(
                count
            )
        )

        emergency_detected = (
            detect_emergency_vehicle(
                vehicles
            )
        )

        lane_stats = analyze_lanes(

            vehicles,

            frame_width
        )

        green_time = (
            calculate_green_signal_time(

                density,

                emergency_detected
            )
        )

        latest_results = {

            "vehicle_count": count,

            "density": density,

            "green_signal_time":
                green_time,

            "emergency_detected":
                emergency_detected,

            "vehicle_stats":
                vehicle_stats,

            "lane_analysis":
                lane_stats,

            "vehicles":
                vehicles
        }

        # Realtime broadcast
        await manager.broadcast(
            latest_results
        )

    return latest_results