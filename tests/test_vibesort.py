from vibesort import vibesort
from dotenv import load_dotenv

load_dotenv()


def test_vibesort():
    assert vibesort([1, 2, 3, 4, 5]) == [1, 2, 3, 4, 5]
    assert vibesort([5, 4, 3, 2, 1]) == [1, 2, 3, 4, 5]
    assert vibesort([1, 3, 2, 5, 4]) == [1, 2, 3, 4, 5]

def test_vibesort_various_models():
    assert vibesort([1, 2, 3, 4, 5], model="gemini-2.5-flash-lite") == [1, 2, 3, 4, 5]
    assert vibesort([5, 4, 3, 2, 1], model="gemini-2.5-flash") == [1, 2, 3, 4, 5]
    assert vibesort([1, 3, 2, 5, 4], model="gemini-2.5-pro") == [1, 2, 3, 4, 5]
    assert vibesort([1, 2, 3, 4, 5], model="gpt-5-nano") == [1, 2, 3, 4, 5]
    assert vibesort([5, 4, 3, 2, 1], model="gpt-5-mini") == [1, 2, 3, 4, 5]
    assert vibesort([1, 3, 2, 5, 4], model="gpt-5") == [1, 2, 3, 4, 5]

def test_long_array():
    assert vibesort([1, 2, 3, 4, 5, 6, 7, 8, 9, 10]) == [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
    assert vibesort([10, 9, 8, 7, 6, 5, 4, 3, 2, 1]) == [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
    assert vibesort([1, 3, 2, 5, 4, 7, 6, 9, 8, 10]) == [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

def test_long_array_various_models():
    assert vibesort([1, 2, 3, 4, 5, 6, 7, 8, 9, 10], model="gemini-2.5-flash-lite") == [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
    assert vibesort([10, 9, 8, 7, 6, 5, 4, 3, 2, 1], model="gemini-2.5-flash") == [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
    assert vibesort([1, 3, 2, 5, 4, 7, 6, 9, 8, 10], model="gemini-2.5-pro") == [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
    assert vibesort([1, 2, 3, 4, 5, 6, 7, 8, 9, 10], model="gpt-5-nano") == [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
    assert vibesort([10, 9, 8, 7, 6, 5, 4, 3, 2, 1], model="gpt-5-mini") == [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
    assert vibesort([1, 3, 2, 5, 4, 7, 6, 9, 8, 10], model="gpt-5") == [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
