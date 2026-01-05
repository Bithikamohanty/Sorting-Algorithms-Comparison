import random
from algorithms.insertion_sort import InsertionSort

if __name__ == "__main__":
    data = [random.randint(0, 50) for _ in range(10)]
    print("Original Data:", data)

    insertion = InsertionSort("Insertion Sort")
    metrics = insertion.run(data)

    print("Sorted Data:  ", data)
    print("\nMetrics:")
    for key, value in metrics.items():
        print(f"  {key}: {value}")
