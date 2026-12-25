import csv

import pytest

from algorithms import benchmark
from algorithms.errors import InvalidArgumentError


def test_benchmark_sort(monkeypatch):
    """Пять замеров длятся 1, 3, 2, 9 и 4 секунды по показаниям тестового таймера."""
    ticks = iter([0, 1, 10, 13, 20, 22, 30, 39, 40, 44])
    monkeypatch.setattr(benchmark, "perf_counter", lambda: next(ticks))
    original = [3, 1, 2]
    inputs = []

    def sort_copy(data):
        assert data == [3, 1, 2]
        assert data is not original
        inputs.append(data)
        data[:] = [1, 2, 3]
        return data

    assert benchmark.benchmark_sort(sort_copy, original) == 3
    assert len(inputs) == 5
    assert len({id(data) for data in inputs}) == 5
    assert original == [3, 1, 2]


@pytest.mark.parametrize("repeats", [4, 5.5])
def test_invalid_repeats(repeats):
    with pytest.raises(InvalidArgumentError):
        benchmark.benchmark_sort(benchmark.merge_sort, [2, 1], repeats)


def test_csv_report(tmp_path, monkeypatch):
    """Для проверки отчета сохраняем CSV во временной папке."""
    monkeypatch.chdir(tmp_path)
    monkeypatch.setattr(benchmark, "SIZES", (10, 20))
    monkeypatch.setattr(benchmark, "benchmark_sort", lambda sort, data: 0.125)
    benchmark.run_benchmark()

    with open("benchmark.csv", newline="", encoding="utf-8") as file:
        rows = list(csv.reader(file))

    assert len(rows) == 21
    expected = {
        (str(size), name, algorithm)
        for size in benchmark.SIZES
        for name in benchmark.GENERATORS
        for algorithm in benchmark.SORTS
    }
    assert {tuple(row[:3]) for row in rows[1:]} == expected
    assert all(float(row[3]) == 0.125 for row in rows[1:])
