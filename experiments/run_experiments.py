import csv
from pathlib import Path
from algorithms.bubble_sort import BubbleSort
from algorithms.insertion_sort import InsertionSort
from algorithms.selection_sort import SelectionSort
from algorithms.merge_sort import MergeSort
from algorithms.quick_sort import QuickSort
from benchmarks.runner import run_single_benchmark
from data.generator import (
    random_list,
    sorted_list,
    reverse_sorted_list,
    nearly_sorted_list,
    duplicate_heavy_list,
)

SIZES = [100, 500, 1000]

DATASETS = [
    ("random", random_list, {}),
    ("sorted", sorted_list, {}),
    ("reverse", reverse_sorted_list, {}),
    ("nearly_sorted", nearly_sorted_list, {"disorder_fraction": 0.1}),
    ("duplicate_heavy", duplicate_heavy_list, {"unique_fraction": 0.7}),
]

ALGORITHMS = [
    BubbleSort(),
    InsertionSort(),
    SelectionSort(),
    MergeSort(),
    QuickSort(),
]

OUTPUT_DIR = Path("results")
OUTPUT_DIR.mkdir(exist_ok=True)
OUTPUT_FILE = OUTPUT_DIR / "benchmark_results.csv"

all_results = []

write_header = not OUTPUT_FILE.exists()

with open(OUTPUT_FILE, mode="a", newline="") as f:
    writer = csv.DictWriter(
        f,
        fieldnames=["algorithm", "distribution", "n", "time_sec", "comparisons", "swaps"],
    )
    if write_header:
        writer.writeheader()

    for algorithm in ALGORITHMS:
        for dataset_name, generator, kwargs in DATASETS:
            for n in SIZES:
                result = run_single_benchmark(
                    algorithm=algorithm,
                    data_generator=generator,
                    n=n,
                    distribution_name=dataset_name,
                    **kwargs,
                )
                all_results.append(result)

                
                print(
                    f"{algorithm.name} | {dataset_name} | n={n} | "
                    f"time={result['time_sec']:.6f}s | "
                    f"comparisons={result['comparisons']} | "
                    f"swaps={result['swaps']}"
                )

                
                writer.writerow(result)

print(f"\n All experiments completed! Results saved to: {OUTPUT_FILE}")
