from .errors import InvalidArgumentError


def gcd_iterative(a: int, b: int) -> int:
    """Итеративный алгоритм Евклида для вычисления НОД."""
    if type(a) is not int or type(b) is not int:
        raise InvalidArgumentError("Алгоритм Евклида выполняется для чисел типа int")
    
    a, b = abs(a), abs(b)
    
    while b > 0:
        a, b = b, a % b

    return a


def gcd_recursive(a: int, b: int) -> int:
    """Рекурсивный алгоритм Евклида для вычисления НОД."""
    if type(a) is not int or type(b) is not int:
        raise InvalidArgumentError("Алгоритм Евклида выполняется для чисел типа int")
    
    a, b = abs(a), abs(b)

    def gcd(a: int, b: int) -> int:
        if b == 0:
            return a
        
        return gcd(b, a % b)

    return gcd(a, b)
    
