# Sorting Algorithm Benchmark

A Python project to empirically analyze and compare classical sorting algorithms under different dataset distributions and input sizes.  
Designed as a **reproducible benchmark tool**.


## Algorithms Implemented

- Bubble Sort 
- Insertion Sort
- Selection Sort
- Merge Sort
- Quick Sort

## Dataset Distributions

- Random
- Already Sorted
- Reverse Sorted
- Nearly Sorted (parameterized disorder)
- Duplicate-Heavy (parameterized duplicacy)

## Metrics Tracked

- Execution time (high-resolution)
- Number of comparisons
- Number of swaps / moves

## Features
- Fully **instrumented algorithms** with metrics tracking
- Clean separation of:
  - Data generation
  - Algorithm logic
  - Benchmark execution
- Results can be **printed** or saved for later analysis
- **Reproducible and extendable** for new algorithms or datasets


## Usage

1. Clone the repo:

1.1 bash
git clone https://github.com/Bithikamohanty/Sorting-Algorithms-Comparison.git
1.2. cd Sorting-Algorithms-Comparison

2. Create and activate a virtual environment:

2.1. python -m venv venv
2.2. venv\Scripts\activate  


3. Install dependencies:

pip install -r requirements.txt


4. Run experiments:

python -m experiments.run_experiments


The console will print algorithm performance for each dataset.
git clone https://github.com/<USERNAME>/Sorting-Algorithms-Comparison.git
cd Sorting-Algorithms-Comparison
