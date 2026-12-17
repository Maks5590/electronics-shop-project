import pytest

from src.phone import Phone


def test_phone_creation():
    phone1 = Phone("iPhone 14", 120000, 5, 2)
    assert str(phone1) == 'iPhone 14'
    assert repr(phone1) == "Phone('iPhone 14', 120000, 5, 2)"
    assert phone1.number_of_sim == 2


def test_phone_number_of_sim_zero():
    phone1 = Phone("iPhone 14", 120000, 5, 2)
    with pytest.raises(ValueError):
        phone1.number_of_sim = 0


def test_phone_number_of_sim_negative():
    phone1 = Phone("iPhone 14", 120000, 5, 2)
    with pytest.raises(ValueError):
        phone1.number_of_sim = -1


def test_phone_inherits_item():
    phone1 = Phone("iPhone 14", 120000, 5, 2)
    assert phone1.calculate_total_price() == 600000
