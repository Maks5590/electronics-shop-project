import pytest

from src.item import Item, InstantiateCSVError
from src.phone import Phone


def test_item_creation():
    item = Item("Смартфон", 10000, 20)
    assert item.name == "Смартфон"
    assert item.price == 10000
    assert item.quantity == 20


def test_calculate_total_price():
    item = Item("Ноутбук", 20000, 5)
    assert item.calculate_total_price() == 100000


def test_apply_discount():
    Item.pay_rate = 0.8
    item = Item("Смартфон", 10000, 20)
    item.apply_discount()
    assert item.price == 8000.0
    Item.pay_rate = 1.0


def test_pay_rate_default():
    assert Item.pay_rate == 1.0


def test_item_all_list():
    Item.all = []
    item1 = Item("Телефон", 5000, 10)
    item2 = Item("Планшет", 15000, 3)
    assert len(Item.all) == 2
    assert item1 in Item.all
    assert item2 in Item.all


def test_name_setter_short():
    item = Item("Телефон", 5000, 10)
    item.name = "Смартфон"
    assert item.name == "Смартфон"


def test_name_setter_long():
    item = Item("Телефон", 5000, 10)
    item.name = "СуперСмартфон"
    assert len(item.name) == 10


def test_string_to_number():
    assert Item.string_to_number("5") == 5
    assert Item.string_to_number("5.0") == 5
    assert Item.string_to_number("5.5") == 5


def test_instantiate_from_csv():
    Item.instantiate_from_csv('src/items.csv')
    assert len(Item.all) == 5
    assert Item.all[0].name == "Смартфон"


def test_repr():
    item = Item("Смартфон", 10000, 20)
    assert repr(item) == "Item('Смартфон', 10000, 20)"


def test_str():
    item = Item("Смартфон", 10000, 20)
    assert str(item) == "Смартфон"


def test_add_item_phone():
    item1 = Item("Смартфон", 10000, 20)
    phone1 = Phone("iPhone 14", 120000, 5, 2)
    assert item1 + phone1 == 25



def test_file_not_found():
    import pytest
    with pytest.raises(FileNotFoundError, match='Отсутствует файл item.csv'):
        Item.instantiate_from_csv('nonexistent.csv')


def test_corrupted_csv():
    import pytest
    import tempfile
    import os
    with tempfile.NamedTemporaryFile(mode='w', suffix='.csv', delete=False) as f:
        f.write('name,price\n')
        f.write('Телефон,10000\n')
        temp_path = f.name
    try:
        with pytest.raises(InstantiateCSVError, match='Файл item.csv поврежден'):
            Item.instantiate_from_csv(temp_path)
    finally:
        os.remove(temp_path)

def test_add_phone_phone():
    phone1 = Phone("iPhone 14", 120000, 5, 2)
    assert phone1 + phone1 == 10


def test_add_wrong_type():
    item1 = Item("Смартфон", 10000, 20)
    with pytest.raises(TypeError):
        item1 + 5
