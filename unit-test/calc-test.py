import pytest
from squarecalculator import calc_square
# Testing with pytest



# Test with positive numbers
def test_positive():
    assert calc_square(2) == 4
    assert calc_square(3) == 9

# Test with negative numbers
def test_negative():
    assert calc_square(-2) == 4
    assert calc_square(-3) == 9


# Test with Zero
def test_zero():
    assert calc_square(0) == 0

