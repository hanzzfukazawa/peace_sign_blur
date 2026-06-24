from pathlib import Path

MODEL_PATH = Path(
    "models/hand_landmarker.task"
)

MAX_HANDS = 2

BLUR_KERNEL_SIZE = (61, 61)

MIN_DETECTION_CONFIDENCE = 0.5
MIN_TRACKING_CONFIDENCE = 0.5

SMOOTHING_WINDOW = 5