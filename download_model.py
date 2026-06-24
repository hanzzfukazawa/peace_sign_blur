from pathlib import Path
import urllib.request

MODEL_URL = (
    "https://storage.googleapis.com/mediapipe-models/"
    "hand_landmarker/"
    "hand_landmarker/"
    "float16/latest/"
    "hand_landmarker.task"
)

MODEL_DIR = Path("models")
MODEL_DIR.mkdir(exist_ok=True)

MODEL_PATH = MODEL_DIR / "hand_landmarker.task"

print("Downloading model...")

urllib.request.urlretrieve(
    MODEL_URL,
    MODEL_PATH
)

print(f"Saved to: {MODEL_PATH}")