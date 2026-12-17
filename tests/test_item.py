from src.item import Item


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
    assert item.name == "СуперСмарт"


def test_string_to_number_int():
    assert Item.string_to_number("5") == 5


def test_string_to_number_float():
    assert Item.string_to_number("5.0") == 5


def test_string_to_number_float_with_decimal():
    assert Item.string_to_number("5.5") == 5


def test_instantiate_from_csv():
    Item.all = []
    Item.instantiate_from_csv()
    assert len(Item.all) == 5
    assert Item.all[0].name == "Смартфон"
    assert Item.all[0].price == 100
    assert Item.all[0].quantity == 1



def test_repr():
    item = Item("Смартфон", 10000, 20)
    assert repr(item) == "Item('Смартфон', 10000, 20)"


def test_str():
    item = Item("Смартфон", 10000, 20)
    assert str(item) == "Смартфон"
