import pytest
from kalkulator import Calculator

@pytest.mark.parametrize("a,b,expected", [
    (1,2,3),(2,4,6),(10,20,30)
    ]
                         )

def test_sum(a, b, expected):
    assert Calculator(a,b).sum() == expected

@pytest.mark.parametrize("a,b,expected", [
    (1, 2, -1),
    (2, 4, -2),
    (10, 20, -10),
])
def test_sub(a, b, expected):
    assert Calculator(a, b).sub() == expected


@pytest.mark.parametrize("a,b,expected", [
    (4, 2, 2),
    (8, 4, 2),
    (10, 2, 5),
])
def test_div(a, b, expected):
    assert Calculator(a, b).div() == expected

    @pytest.mark.parametrize("a,b,expected", [
        (4, 2, 8),
        (8, 4, 32),
        (10, 2, 20),
    ])
    def test_mul(a, b, expected):
        assert Calculator(a, b).mul() == expected