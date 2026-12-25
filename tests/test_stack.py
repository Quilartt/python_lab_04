import pytest

from algorithms.errors import EmptyStackError
from algorithms.stack import Stack


def test_lifo():
    stack = Stack[int]()
    for x in [10, 20, 30]:
        stack.push(x)

    assert stack.pop() == 30
    assert stack.pop() == 20
    assert stack.pop() == 10
    assert len(stack) == 0


def test_peek_keeps_top():
    stack = Stack[str]()
    stack.push("first")
    stack.push("second")

    assert stack.peek() == "second"
    assert len(stack) == 2
    assert stack.pop() == "second"


def test_empty_stack():
    stack = Stack[int]()
    with pytest.raises(EmptyStackError):
        stack.pop()
    with pytest.raises(EmptyStackError):
        stack.peek()


def test_stack_invariant():
    """Стек непуст тогда и только тогда, когда его длина больше нуля."""
    stack = Stack[int]()
    assert not stack
    for value in (0, 1, 2):
        stack.push(value)
        assert bool(stack) == (len(stack) > 0)

    for _ in range(3):
        stack.pop()
        assert bool(stack) == (len(stack) > 0)


def test_separate_stacks():
    first = Stack[int]()
    second = Stack[int]()
    first.push(5)
    assert len(second) == 0
