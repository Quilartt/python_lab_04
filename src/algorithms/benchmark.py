import csv
from collections.abc import Callable
from time import perf_counter
from statistics import median

from .sorting import bubble_sort, merge_sort
from .errors import InvalidArgumentError
from .generators import (
    random_data,
    sorted_data,
    reversed_data,
    duplicates_data,
    nearly_sorted_data,
)


SIZES = (100, 1000, 10000)
SEED = 87

SORTS = {
    "Bubble Sort": bubble_sort,
    "Merge Sort": merge_sort,
}

GENERATORS = {
    "Random": random_data,
    "Sorted": sorted_data,
    "Reversed": reversed_data,
    "Duplicates": duplicates_data,
    "Nearly sorted": nearly_sorted_data,
}


def benchmark_sort(
    sort_func: Callable[[list[int]], list[int]],
    data: list[int],
    repeats: int = 5,
) -> float:
    """Возвращает медианное время выполнения сортировки."""

    if type(repeats) is not int or repeats < 5:
        raise InvalidArgumentError("Количество повторов должно быть не менее 5")
    times = []

    for _ in range(repeats):
        data_copy = data[:]
        start = perf_counter()
    
        sort_func(data_copy)
    
        end = perf_counter()
    
        times.append(end - start)

    return median(times)


def run_benchmark() -> None:
    """Запускает сравнение алгоритмов сортировки."""
    with open("benchmark.csv", "w", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)
        writer.writerow(["Size", "Data type", "Algorithm", "Median_time (s)"])

        for size in SIZES:
            for name, func in GENERATORS.items():
                data = func(size, SEED)

                for name_of_sort, sort in SORTS.items():
                    elapsed = benchmark_sort(sort, data)
                    print(f"{size} | {name} | {name_of_sort} | {elapsed:0.6f}")
                    writer.writerow([size, name, name_of_sort, round(elapsed, 6)])



if __name__ == "__main__":
    run_benchmark()