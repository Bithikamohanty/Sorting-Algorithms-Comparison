from typing import List, Any
from algorithms.base import BaseSortingAlgorithm

class MergeSort(BaseSortingAlgorithm):
    def __init__(self):
        super().__init__("Merge Sort")

    def sort(self, data: List[Any]) -> List[Any]:
        return self._merge_sort(data)

    def _merge_sort(self, data: List[Any]) -> List[Any]:
        if len(data) <= 1:
            return data

        mid = len(data) // 2
        left = self._merge_sort(data[:mid])
        right = self._merge_sort(data[mid:])
        return self._merge(left, right)

    def _merge(self, left: List[Any], right: List[Any]) -> List[Any]:
        result = []
        i = j = 0
        while i < len(left) and j < len(right):
            self.tracker.increment_comparisons()
            if left[i] <= right[j]:
                result.append(left[i])
                i += 1
                self.tracker.increment_swaps()  # treat append as move
            else:
                result.append(right[j])
                j += 1
                self.tracker.increment_swaps()
        # remaining elements
        for k in range(i, len(left)):
            result.append(left[k])
            self.tracker.increment_swaps()
        for k in range(j, len(right)):
            result.append(right[k])
            self.tracker.increment_swaps()
        return result
