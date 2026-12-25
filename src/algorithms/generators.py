import random
from .errors import InvalidArgumentError


def validate_random(n: int, seed: int | float | str | None = None) -> random.Random:
    """Проверяет аргументы и создаёт генератор случайных чисел."""
    if type(n) is not int or n < 0:
        raise InvalidArgumentError(
            "Кол-во элементов должно быть неотрицательным целым числом")
    try:
        generator = random.Random(seed)
    except TypeError as error:
        raise InvalidArgumentError("Недопустимый тип seed") from error
    return generator


def random_data(n: int, seed: int | float | str | None = None) -> list[int]:
    """Генерирует список случайных целых чисел."""
    
    generator = validate_random(n, seed)
    limit = n ** 2
    return [generator.randint(-limit, limit) for _ in range(n)]


def sorted_data(n: int, seed: int | float | str | None = None) -> list[int]:
    """Генерирует отсортированный список."""

    generator = validate_random(n, seed)

    total = generator.randint(-1000, 1000)
    res = []
    for _ in range(n):
        total += generator.randint(0, 100)
        res.append(total)
    return res


def reversed_data(n: int, seed: int | float | str | None = None) -> list[int]:
    """Генерирует список в обратном порядке"""

    return sorted_data(n, seed)[::-1]


def duplicates_data(n: int, seed: int | float | str | None = None) -> list[int]:
    """Генерирует список с большим количеством дубликатов."""
    generator = validate_random(n, seed)

    limit = generator.randint(-10000, 10000)

    return [generator.randint(limit, limit + 10) for _ in range(n)]


def nearly_sorted_data(n: int, seed: int | float | str | None = None) -> list[int]:
    """Генерирует практически отсортированный список."""
    generator = validate_random(n, seed)
    
    total = generator.randint(-1000, 1000)
    res = []
    for _ in range(n):
        total += generator.randint(-10, 100)
        res.append(total)
    return res

