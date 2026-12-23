import pytest
from calculator import add

@pytest.fixture
def sample_data():
    return [1,2,3,4,5]

def test_fix(sample_data):
    assert sum(sample_data) == 15

def test_add():
    assert add(1, 2) == 3
    assert add(1, 3) == 4
    assert add(0, 0) == 0
    assert add(-1, 1) == 0

def test_add_2():
    assert add(-1000, 1000) == 0

@pytest.mark.parametrize("a, b, expected",
    [
        (1, 2, 3),
        (1, 3, 4),
        (0, 0, 0),
        (-1, 1, 0),
    ])
def test_add_parametrized(a, b, expected):
    assert add(a, b) == expected