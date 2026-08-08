import pytest

from calc import divide


def test_divide_by_zero():
    with pytest.raises(ValueError, match="must not be zero"):
        divide(10, 0)


def test_divide_normal():
    assert divide(10, 2) == 5.0