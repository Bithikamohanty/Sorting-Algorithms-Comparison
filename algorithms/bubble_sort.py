# algorithms/bubble_sort.py
from algorithms.base import BaseSortingAlgorithm


class BubbleSort(BaseSortingAlgorithm):
    def __init__(self):
        super().__init__(name="Bubble Sort")

    def sort(self, data):
        n = len(data)

        for i in range(n):
            for j in range(0, n - i - 1):
                self.tracker.increment_comparisons()

                if data[j] > data[j + 1]:
                    self.tracker.increment_swaps()
                    data[j], data[j + 1] = data[j + 1], data[j]

        return data