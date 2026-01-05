import time


class MetricsTracker:
    def __init__(self):
        self.reset()

    def reset(self):
        self.comparisons = 0
        self.swaps = 0
        self.start_time = None
        self.end_time = None

    def start_timer(self):
        self.start_time = time.perf_counter()

    def stop_timer(self):
        self.end_time = time.perf_counter()

    def increment_comparisons(self, count: int = 1):
        self.comparisons += count

    def increment_swaps(self, count: int = 1):
        self.swaps += count

    def snapshot(self):
        return {
            "time_sec": self.end_time - self.start_time,
            "comparisons": self.comparisons,
            "swaps": self.swaps,
        }
