import cv2

from config import (
    MODEL_PATH,
    MAX_HANDS,
    BLUR_KERNEL_SIZE,
    SMOOTHING_WINDOW,
)

from gesture_detector import GestureDetector
from utils.fps import FPSCounter
from utils.smoothing import BooleanSmoother


def draw_status(
    frame,
    detected: bool,
    fps: float
):
    cv2.putText(
        frame,
        f"FPS: {fps:.1f}",
        (10, 30),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.8,
        (0, 255, 0),
        2
    )

    if detected:
        cv2.putText(
            frame,
            "Peace Sign Detected",
            (10, 70),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.8,
            (0, 255, 0),
            2
        )

        cv2.putText(
            frame,
            "Blur Active",
            (10, 110),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.8,
            (0, 255, 0),
            2
        )


def main():

    try:
        detector = GestureDetector(
            MODEL_PATH,
            MAX_HANDS
        )

    except Exception as e:
        print(e)
        return

    cap = cv2.VideoCapture(0)

    if not cap.isOpened():
        print(
            "Unable to access webcam."
        )
        return

    fps_counter = FPSCounter()

    smoother = BooleanSmoother(
        SMOOTHING_WINDOW
    )

    while True:

        success, frame = cap.read()

        if not success:
            print(
                "Failed to read frame."
            )
            break

        frame = cv2.flip(
            frame,
            1
        )

        detected = detector.detect(
            frame
        )

        detected = smoother.update(
            detected
        )

        output = frame

        if detected:
            output = cv2.GaussianBlur(
                frame,
                BLUR_KERNEL_SIZE,
                0
            )

        fps = fps_counter.update()

        draw_status(
            output,
            detected,
            fps
        )

        cv2.imshow(
            "Peace Sign Blur",
            output
        )

        key = cv2.waitKey(1)

        if key == 27:
            break

    cap.release()

    cv2.destroyAllWindows()


if __name__ == "__main__":
    main()