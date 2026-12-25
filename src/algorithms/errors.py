class AlgorithmError(Exception):
    """Базовая ошибка пакета"""


class InvalidArgumentError(AlgorithmError):
    """Недопустимый аргумент"""


class EmptyStackError(AlgorithmError):
    """Обращение к пустому стеку"""