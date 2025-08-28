import pytest
from basics import safe_div, slugify, median

# --- safe_div tests ---
def test_safe_div_basic():
    assert safe_div(10, 2) == 5
    assert safe_div(5, -2) == -2.5

def test_safe_div_zero_divisor():
    assert safe_div(10, 0) is None

def test_safe_div_negative_and_float():
    assert safe_div(-10, 2.5) == -4.0
    assert safe_div(7.5, -2.5) == -3.0


# --- slugify tests ---
def test_slugify_basic():
    assert slugify(" Hello, World! ") == "hello-world"
    assert slugify("A—B") == "ab"

def test_slugify_multiple_spaces():
    assert slugify("  many   spaces here ") == "many-spaces-here"

def test_slugify_punctuation_clusters():
    assert slugify("wow!!! such---test") == "wow-such---test"

def test_slugify_long_string():
    s = "Word " * 1000
    result = slugify(s)
    assert result.count("word") == 1000
    assert "--" not in result  # no double hyphens


# --- median tests ---
def test_median_odd():
    assert median([3, 1, 2]) == 2

def test_median_even():
    assert median([1, 2, 3, 4]) == 2.5

def test_median_negative_and_float():
    assert median([-1.5, 0, 2.5]) == 0
    assert median([1.5, 2.5, 3.5, 4.5]) == 3.0

def test_median_empty():
    with pytest.raises(ValueError, match="empty"):
        median([])

def test_median_large_list():
    nums = list(range(1_000_000))
    assert median(nums) == 499_999.5
