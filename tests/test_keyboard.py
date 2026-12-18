import pytest

from src.keyboard import Keyboard


def test_keyboard_creation():
    kb = Keyboard('Dark Project KD87A', 9600, 5)
    assert str(kb) == "Dark Project KD87A"
    assert kb.price == 9600
    assert kb.quantity == 5


def test_keyboard_default_language():
    kb = Keyboard('Dark Project KD87A', 9600, 5)
    assert str(kb.language) == "EN"


def test_keyboard_change_lang():
    kb = Keyboard('Dark Project KD87A', 9600, 5)
    kb.change_lang()
    assert str(kb.language) == "RU"
    kb.change_lang()
    assert str(kb.language) == "EN"


def test_keyboard_language_no_setter():
    kb = Keyboard('Dark Project KD87A', 9600, 5)
    with pytest.raises(AttributeError):
        kb.language = 'CH'


def test_keyboard_repr():
    kb = Keyboard('Dark Project KD87A', 9600, 5)
    assert repr(kb) == "Keyboard('Dark Project KD87A', 9600, 5)"


def test_keyboard_inherits_item():
    kb = Keyboard('Dark Project KD87A', 9600, 5)
    assert kb.calculate_total_price() == 48000
