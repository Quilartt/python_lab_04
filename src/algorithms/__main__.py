"""Примеры использования пакета algorithms."""

from .gcd import gcd_iterative, gcd_recursive
from .generators import random_data
from .sorting import bubble_sort, merge_sort
from .stack import Stack


def main() -> None:
    a, b = 48, 18
    print(f"НОД чисел {a} и {b}")
    print("Итеративно:", gcd_iterative(a, b))
    print("Рекурсивно:", gcd_recursive(a, b))

    data = random_data(8, seed=87)
    print("\nИсходный список:", data)
    print("Пузырьковая сортировка:", bubble_sort(data))
    print("Сортировка слиянием:", merge_sort(data))

    values = [5, -3, -5, 3, 1]
    print("\nСортировка по модулю")
    print("До:", values)
    print("После:", merge_sort(values, key=abs))

    stack = Stack[int]()
    print("\nДобавляем в стек 10, 20, 30")
    for value in (10, 20, 30):
        stack.push(value)
    print("Верхний элемент:", stack.peek())
    print("Размер после просмотра:", len(stack))
    while stack:
        print("Извлечено:", stack.pop())
    print("Осталось элементов:", len(stack))


if __name__ == "__main__":
    main()
