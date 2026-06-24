import time


class FPSCounter:
    def __init__(self):
        self.prev_time = time.perf_counter()
        self.fps = 0.0

    def update(self) -> float:
        current = time.perf_counter()

        dt = current - self.prev_time

        self.prev_time = current

        if dt > 0:
            self.fps = 1.0 / dt

        return self.fps