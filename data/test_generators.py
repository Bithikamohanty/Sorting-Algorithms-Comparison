from data.generator import random_list, sorted_list, nearly_sorted_list, duplicate_heavy_list

if __name__ == "__main__":
    print("Random:", random_list(10))
    print("Sorted:", sorted_list(10))
    print("Reverse:", sorted_list(10, ascending=False))
    print("Nearly Sorted:", nearly_sorted_list(10, disorder_fraction=0.2))
    print("Duplicate Heavy:", duplicate_heavy_list(10, unique_fraction=0.3))
