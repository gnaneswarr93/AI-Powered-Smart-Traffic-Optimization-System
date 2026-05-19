from ultralytics import YOLO

import cv2

import os

# Load better YOLO model
# More accurate than yolov8n
model = YOLO("yolov8m.pt")

# Vehicle classes from COCO dataset
vehicle_classes = {

    2: "car",
    3: "motorcycle",
    5: "bus",
    7: "truck"
}

# Create outputs directory
os.makedirs(
    "outputs",
    exist_ok=True
)

def detect_vehicles(frame):

    """
    Advanced AI traffic detection
    using YOLOv8 tracking.
    """

    # YOLO tracking
    results = model.track(

        frame,

        persist=True,

        conf=0.35,

        iou=0.45,

        imgsz=1280,

        verbose=False
    )

    # Total count
    vehicle_count = 0

    # Vehicle statistics
    vehicle_stats = {

        "car": 0,
        "motorcycle": 0,
        "bus": 0,
        "truck": 0
    }

    # Store detections
    detected_vehicles = []

    # Process detections
    for box in results[0].boxes:

        # Class ID
        cls = int(box.cls[0])

        # Confidence score
        confidence = float(box.conf[0])

        # Process only vehicles
        if cls in vehicle_classes:

            vehicle_name = (
                vehicle_classes[cls]
            )

            # Vehicle-specific thresholds
            thresholds = {

                "car": 0.45,

                "motorcycle": 0.20,

                "bus": 0.45,

                "truck": 0.45
            }

            # Ignore weak detections
            if confidence < thresholds[vehicle_name]:

                continue

            # Bounding box
            x1, y1, x2, y2 = map(
                int,
                box.xyxy[0]
            )

            # Area filtering
            width = x2 - x1

            height = y2 - y1

            area = width * height

            # Ignore tiny objects
            if area < 500:

                continue

            # Increment counters
            vehicle_count += 1

            vehicle_stats[
                vehicle_name
            ] += 1

            # Tracking ID
            track_id = None

            if box.id is not None:

                track_id = int(
                    box.id[0]
                )

            # Store detection
            detected_vehicles.append({

                "id": track_id,

                "type": vehicle_name,

                "confidence": round(
                    confidence,
                    2
                ),

                "bbox": [
                    x1,
                    y1,
                    x2,
                    y2
                ]
            })

            # Box color
            color = (0, 255, 0)

            if vehicle_name == "motorcycle":

                color = (255, 255, 0)

            elif vehicle_name == "bus":

                color = (0, 0, 255)

            elif vehicle_name == "truck":

                color = (255, 0, 255)

            # Draw rectangle
            cv2.rectangle(

                frame,

                (x1, y1),

                (x2, y2),

                color,

                2
            )

            # Detection label
            label = (

                f"{vehicle_name} "

                f"{confidence:.2f}"

                f" ID:{track_id}"
            )

            # Draw label
            cv2.putText(

                frame,

                label,

                (x1, y1 - 10),

                cv2.FONT_HERSHEY_SIMPLEX,

                0.6,

                color,

                2
            )

    # Analytics overlay
    cv2.putText(

        frame,

        f"Vehicles: {vehicle_count}",

        (20, 40),

        cv2.FONT_HERSHEY_SIMPLEX,

        1,

        (0, 0, 255),

        3
    )

    # Save latest frame
    cv2.imwrite(

        "outputs/detection.jpg",

        frame
    )

    # Show live AI detection
    cv2.imshow(

        "AI Smart Traffic Detection",

        frame
    )

    cv2.waitKey(1)

    # Debug logs
    print(
        "Vehicle Count:",
        vehicle_count
    )

    print(
        "Vehicle Statistics:",
        vehicle_stats
    )

    # Return analytics
    return (

        frame,

        vehicle_count,

        vehicle_stats,

        detected_vehicles
    )