from typing import List, Any
from algorithms.base import BaseSortingAlgorithm
import random

class QuickSort(BaseSortingAlgorithm):
    def __init__(self):
        super().__init__("Quick Sort")

    def sort(self, data: List[Any]) -> List[Any]:
        """
        Public sort method. Sorts the data in-place and returns it.
        """
        self._quick_sort(data, 0, len(data) - 1)
        return data

    def _quick_sort(self, data: List[Any], low: int, high: int):
        """
        Internal recursive quicksort method.
        """
        if low < high:
            pi = self._partition(data, low, high)
            self._quick_sort(data, low, pi - 1)
            self._quick_sort(data, pi + 1, high)

    def _partition(self, data: List[Any], low: int, high: int) -> int:
        """
        Partition the array and return the pivot index.
        Uses a randomized pivot to avoid worst-case recursion.
        """
        # Random pivot selection
        pivot_index = random.randint(low, high)
        data[pivot_index], data[high] = data[high], data[pivot_index]
        pivot = data[high]

        i = low - 1
        for j in range(low, high):
            self.tracker.increment_comparisons()
            if data[j] <= pivot:
                i += 1
                data[i], data[j] = data[j], data[i]
                self.tracker.increment_swaps()
        # Place pivot in the correct position
        data[i + 1], data[high] = data[high], data[i + 1]
        self.tracker.increment_swaps()
        return i + 1
