from .errors import EmptyStackError


class Stack[T]:
    """Реализация стека"""
    def __init__(self) -> None:
        self.items: list[T] = []

    def push(self, x: T) -> None:
        """Добавить элемент в стек"""
        self.items.append(x)

    def pop(self) -> T:
        """Удаляет верхний элемент стека и возвращает его.
        Raises:
            EmptyStackError: Если стек пуст."""
        if not self:
            raise EmptyStackError("Стек пуст")
        return self.items.pop()

    def peek(self) -> T:
        """Просмотреть верхний элемент стека.
        Raises:
            EmptyStackError: Если стек пуст."""
        if not self:
            raise EmptyStackError("Стек пуст")
        return self.items[-1]

    def __len__(self) -> int:
        return len(self.items)

    def __bool__(self) -> bool:
        return bool(self.items)

    