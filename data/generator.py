import random
from typing import List

def random_list(size: int, min_val: int = 0, max_val: int = 100) -> List[int]:
    """Generate a completely random list"""
    return [random.randint(min_val, max_val) for _ in range(size)]

def sorted_list(size: int, ascending: bool = True) -> List[int]:
    """Generate a sorted list"""
    lst = list(range(size))
    if not ascending:
        lst.reverse()
    return lst

def reverse_sorted_list(size: int) -> List[int]:
    """Generate a reverse sorted list"""
    return list(range(size, 0, -1))

def nearly_sorted_list(size: int, disorder_fraction: float = 0.1) -> List[int]:
    """
    Generate a nearly sorted list.
    disorder_fraction: fraction of elements to shuffle
    """
    lst = list(range(size))
    num_disorder = max(1, int(size * disorder_fraction))
    indices = random.sample(range(size), num_disorder)
    for i in indices:
        swap_with = random.randint(0, size - 1)
        lst[i], lst[swap_with] = lst[swap_with], lst[i]
    return lst

def duplicate_heavy_list(size: int, unique_fraction: float = 0.3, min_val: int = 0, max_val: int = 50) -> List[int]:
    """
    Generate a list with many duplicates.
    unique_fraction: fraction of elements that are unique
    """
    num_unique = max(1, int(size * unique_fraction))
    unique_values = [random.randint(min_val, max_val) for _ in range(num_unique)]
    lst = [random.choice(unique_values) for _ in range(size)]
    random.shuffle(lst)
    return lst
