from collections import deque


class BooleanSmoother:
    """
    Simple temporal smoothing.

    Reduces flickering caused by
    occasional landmark detection failures.
    """

    def __init__(self, size: int = 5):
        self.buffer = deque(maxlen=size)

    def update(self, value: bool) -> bool:
        self.buffer.append(value)

        true_count = sum(self.buffer)

        return true_count > len(self.buffer) / 2