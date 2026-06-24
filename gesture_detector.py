from pathlib import Path
from typing import List

import cv2
import mediapipe as mp
import numpy as np

from mediapipe.tasks.python import vision
from mediapipe.tasks.python import BaseOptions


class GestureDetector:
    """
    Detects peace sign using
    MediaPipe Tasks API.
    """

    def __init__(
        self,
        model_path: Path,
        max_hands: int = 2
    ):
        try:
            options = vision.HandLandmarkerOptions(
                base_options=BaseOptions(
                    model_asset_path=str(model_path)
                ),
                running_mode=vision.RunningMode.IMAGE,
                num_hands=max_hands,
            )

            self.detector = vision.HandLandmarker.create_from_options(
                options
            )

        except Exception as e:
            raise RuntimeError(
                f"Failed to load model: {e}"
            ) from e

    @staticmethod
    def finger_extended(
        landmarks,
        tip_idx: int,
        pip_idx: int
    ) -> bool:
        """
        Determines whether a finger
        is extended.

        MediaPipe coordinate system:
        Smaller Y means higher on screen.
        """

        tip = landmarks[tip_idx]
        pip = landmarks[pip_idx]

        return tip.y < pip.y

    def is_peace_sign(
        self,
        landmarks
    ) -> bool:

        index_up = self.finger_extended(
            landmarks,
            8,
            6
        )

        middle_up = self.finger_extended(
            landmarks,
            12,
            10
        )

        ring_up = self.finger_extended(
            landmarks,
            16,
            14
        )

        pinky_up = self.finger_extended(
            landmarks,
            20,
            18
        )

        return (
            index_up
            and middle_up
            and not ring_up
            and not pinky_up
        )

    def detect(
        self,
        frame: np.ndarray
    ) -> bool:
        """
        Returns True if any detected hand
        forms a peace sign.
        """

        rgb = cv2.cvtColor(
            frame,
            cv2.COLOR_BGR2RGB
        )

        mp_image = mp.Image(
            image_format=mp.ImageFormat.SRGB,
            data=rgb
        )

        result = self.detector.detect(
            mp_image
        )

        if not result.hand_landmarks:
            return False

        for hand_landmarks in result.hand_landmarks:

            if self.is_peace_sign(
                hand_landmarks
            ):
                return True

        return False