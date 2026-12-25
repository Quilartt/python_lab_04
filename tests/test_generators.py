import random

import pytest

from algorithms.errors import InvalidArgumentError
from algorithms.generators import (
    duplicates_data,
    nearly_sorted_data,
    random_data,
    reversed_data,
    sorted_data,
)


GENERATORS = [random_data, sorted_data, reversed_data, duplicates_data, nearly_sorted_data]


@pytest.mark.parametrize("generate", GENERATORS)
def test_size_and_seed(generate):
    assert generate(0, seed=87) == []
    data = generate(100, seed=0)
    assert len(data) == 100
    assert all(type(x) is int for x in data)
    assert data == generate(100, seed=0)
    assert data != generate(100, seed=87)


@pytest.mark.parametrize("generate", GENERATORS)
def test_global_random_state(generate):
    state = random.getstate()
    try:
        generate(50, seed=87)
        assert random.getstate() == state
    finally:
        random.setstate(state)


@pytest.mark.parametrize("n, seed", [(-1, 87), (True, 87), (10, [])])
def test_invalid_arguments(n, seed):
    """Все генераторы используют одну проверку аргументов."""
    with pytest.raises(InvalidArgumentError):
        random_data(n, seed)


def test_sorted_data():
    data = sorted_data(100, seed=87)
    assert data == sorted(data)


def test_reversed_data():
    data = reversed_data(100, seed=87)
    assert data == sorted(data, reverse=True)


def test_duplicates_data():
    data = duplicates_data(100, seed=87)
    assert len(set(data)) <= 11


def test_nearly_sorted_data():
    """В этом наборе есть спуски, но большинство пар идут по возрастанию."""
    data = nearly_sorted_data(1000, seed=87)
    drops = sum(a > b for a, b in zip(data, data[1:]))
    assert 0 < drops < 200
