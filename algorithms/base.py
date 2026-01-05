from abc import ABC, abstractmethod
from typing import List, Dict, Any
from metrics.tracker import MetricsTracker

class BaseSortingAlgorithm(ABC):
    """
    Abstract base class for sorting algorithms.
    Provides a structure for implementing sorting algorithms with metrics tracking.
    """

    def __init__(self, name: str):
        self.name = name
        self.tracker = MetricsTracker()

    @abstractmethod
    def sort(self, data: List[Any]) -> List[Any]:
        """
        Abstract method to sort the data.
        Must be implemented by subclasses.
        """
        pass

    def run(self, data: List[Any]) -> dict:
        """
        Executes the sort while tracking metrics and execution time. 
        Returns a dictionary of metrics.
        """
        self.tracker.reset()
        self.tracker.start_timer()
        sorted_data = self.sort(list(data))  # copy to avoid modifying original
        self.tracker.stop_timer()
        metrics_snapshot = self.tracker.snapshot()
        metrics_snapshot["algorithm"] = self.name
        return metrics_snapshot