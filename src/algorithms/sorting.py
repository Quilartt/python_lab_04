from collections.abc import Callable
from typing import Any
from .errors import InvalidArgumentError


def use_key(x: int, user_key: Callable[[int], Any] | None) -> Any:
    """Применяет ключ к значению."""
    if user_key is None:
        return x
    return user_key(x)


def validate_data(
    data: list[int],
    key: Callable[[int], Any] | None = None
) -> None:
    """Проверяет корректность входных данных сортировки."""
    if not isinstance(data, list):
        raise InvalidArgumentError("Должен быть передан список")
    for x in data:
        if type(x) is not int:
            raise InvalidArgumentError("Элементы списка должны быть типа int")
    if key is not None and not callable(key):
        raise InvalidArgumentError("key должен быть вызываемым объектом")


def bubble_sort(
    data: list[int],
    key: Callable[[int], Any] | None = None
) -> list[int]:
    """Возвращает новый список, отсортированный пузырьковым методом.

    Исходный список не изменяется. Параметр key задаёт функцию
    вычисления ключа сравнения. Сортировка устойчивая.

    Raises:
        InvalidArgumentError: Если передан не список целых чисел
            или key не является вызываемым объектом и не равен None.
    """
    validate_data(data, key)
        
    tmp_data = data[:]
    n = len(tmp_data)

    keys = [use_key(x, key) for x in tmp_data]
    
    for y in range(n - 1):
        swapped = False
        for x in range(1, n - y):
            if keys[x - 1] > keys[x]:
                tmp_data[x], tmp_data[x - 1] = tmp_data[x - 1], tmp_data[x]
                keys[x], keys[x - 1] = keys[x - 1], keys[x]
                swapped = True
        if not swapped:
            break

    return tmp_data

def merge(
    left: list[tuple[Any, int]],
    right: list[tuple[Any, int]],
) -> list[tuple[Any, int]]:
    """Слияние двух отсортированных списков."""
    res = []
    i = 0
    j = 0
    while i < len(left) and j < len(right):
        if left[i][0] <= right[j][0]:
            res.append(left[i])
            i += 1
        else:
            res.append(right[j])
            j += 1
    res.extend(left[i:])
    res.extend(right[j:])
    return res


def merge_sort(data: list[int], key: Callable[[int], Any] | None = None) -> list[int]:
    """Возвращает новый список, отсортированный методом слияния.

    Исходный список не изменяется. Параметр key задаёт функцию
    вычисления ключа сравнения. Сортировка устойчивая.

    Raises:
        InvalidArgumentError: Если передан не список целых чисел
            или key не является вызываемым объектом и не равен None.
    """
    validate_data(data, key)
    pairs = [(use_key(x, key), x) for x in data]

    def merge_sort_recursive(data: list[tuple[Any, int]]) -> list[tuple[Any, int]]:
        if len(data) <= 1:
            return data[:]

        mid = len(data) // 2

        left = merge_sort_recursive(data[:mid])
        right = merge_sort_recursive(data[mid:])

        return merge(left, right)

    sorted_pairs = merge_sort_recursive(pairs)
    return [x[1] for x in sorted_pairs]
