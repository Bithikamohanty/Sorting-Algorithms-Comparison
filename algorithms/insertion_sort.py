from typing import List, Any
from algorithms.base import BaseSortingAlgorithm


class InsertionSort(BaseSortingAlgorithm):
    def __init__(self):
        super().__init__(name="Insertion Sort")

    def sort(self, data: List[Any]) -> List[Any]:
        n = len(data)

        for i in range(1, n):
            key = data[i]
            j = i - 1

            while j >= 0:
                self.tracker.increment_comparisons()

                if data[j] > key:
                    data[j + 1] = data[j]
                    self.tracker.increment_swaps()
                    j -= 1
                else:
                    break

            data[j + 1] = key
            self.tracker.increment_swaps()

        return data
