import sys
import os
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

import pytest
from streak import longest_positive_streak

def test_empty_list():
    assert longest_positive_streak([]) == 0

def test_all_negative_or_zero():
    assert longest_positive_streak([0, -1, -2, 0, -5]) == 0

def test_single_positive():
    assert longest_positive_streak([5]) == 1

def test_multiple_streaks():
    nums = [2, 3, -1, 5, 6, 7, 0, 4, 4, -2, 1, 2, 3]
    assert longest_positive_streak(nums) == 3

def test_leading_and_trailing():
    assert longest_positive_streak([1, 2, 3, 0, -1, 4, 5]) == 3

def test_all_positive():
    assert longest_positive_streak([1, 1, 1]) == 3

def test_zero_breaks():
    assert longest_positive_streak([1, 2, 0, 3, 4, 0, 5]) == 2

def test_example_from_brief():
    assert longest_positive_streak([2, 3, -1, 5, 6, 7, 0, 4]) == 3