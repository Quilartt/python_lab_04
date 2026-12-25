import pytest

from algorithms.errors import InvalidArgumentError
from algorithms.gcd import gcd_iterative, gcd_recursive


@pytest.mark.parametrize("gcd", [gcd_iterative, gcd_recursive])
@pytest.mark.parametrize("a, b, expected", [
    (48, 18, 6),
    (7, 13, 1),
    (0, 0, 0),
    (0, -5, 5),
    (-5, 0, 5),
    (18, -48, 6),
])
def test_gcd(gcd, a, b, expected):
    assert gcd(a, b) == expected


@pytest.mark.parametrize("gcd", [gcd_iterative, gcd_recursive])
@pytest.mark.parametrize("a, b", [
    (True, 5),
    (2, "3"),
])
def test_invalid_arguments(gcd, a, b):
    with pytest.raises(InvalidArgumentError):
        gcd(a, b)
