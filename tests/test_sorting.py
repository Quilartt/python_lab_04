import random

import pytest

from algorithms.errors import InvalidArgumentError
from algorithms.sorting import bubble_sort, merge_sort


@pytest.mark.parametrize("sort_func", [bubble_sort, merge_sort])
@pytest.mark.parametrize("data", [
    [],
    [7],
    [1, 2, 3, 4],
    [5, 4, 3, 2, 1],
    [0, -5, 2, -5, 0, 2],
])
def test_sorting(sort_func, data):
    original = data[:]
    result = sort_func(data)

    assert result == sorted(original)
    assert data == original
    assert result is not data


@pytest.mark.parametrize("sort_func", [bubble_sort, merge_sort])
def test_random_lists(sort_func):
    rng = random.Random(87)
    for size in (3, 100, 257):
        data = [rng.randint(-50, 50) for _ in range(size)]
        expected = sorted(data)
        assert sort_func(data) == expected


@pytest.mark.parametrize("sort_func", [bubble_sort, merge_sort])
def test_stable_sort(sort_func):
    """Числа с одинаковым модулем сохраняют исходный порядок."""
    data = [5, -3, -5, 3, 1]
    result = sort_func(data, key=abs)

    assert result == [1, -3, 3, 5, -5]
    assert data == [5, -3, -5, 3, 1]


@pytest.mark.parametrize("sort_func", [bubble_sort, merge_sort])
@pytest.mark.parametrize("data", [(1, 2), [1, True]])
def test_invalid_data(sort_func, data):
    with pytest.raises(InvalidArgumentError):
        sort_func(data)


@pytest.mark.parametrize("sort_func", [bubble_sort, merge_sort])
def test_invalid_key(sort_func):
    with pytest.raises(InvalidArgumentError):
        sort_func([], key=42)
