from typing import List, Any
from algorithms.base import BaseSortingAlgorithm

class SelectionSort(BaseSortingAlgorithm):
    def __init__(self):
        super().__init__("Selection Sort")

    def sort(self, data: List[Any]) -> List[Any]:
        n = len(data)
        for i in range(n):
            min_idx = i
            for j in range(i + 1, n):
                self.tracker.increment_comparisons()
                if data[j] < data[min_idx]:
                    min_idx = j
            if min_idx != i:
                data[i], data[min_idx] = data[min_idx], data[i]
                self.tracker.increment_swaps()
        return data
