import csv


class Item:
    """Класс для представления товара в магазине."""
    pay_rate = 1.0
    all = []

    def __init__(self, name: str, price: float, quantity: int) -> None:
        """Создание экземпляра класса Item."""
        self.__name = name
        self.price = price
        self.quantity = quantity
        Item.all.append(self)

    @property
    def name(self):
        """Геттер для приватного атрибута name."""
        return self.__name

    @name.setter
    def name(self, value: str):
        """Сеттер с обрезкой до 10 символов."""
        if len(value) <= 10:
            self.__name = value
        else:
            self.__name = value[:10]

    def calculate_total_price(self) -> float:
        """Общая стоимость товара."""
        return self.price * self.quantity

    def apply_discount(self) -> None:
        """Применяет скидку."""
        self.price = self.price * self.pay_rate

    @classmethod
    def instantiate_from_csv(cls, path):
        """Инициализирует экземпляры данными из файла по пути path."""
        cls.all = []
        with open(path, 'r', encoding='windows-1251') as file:
            reader = csv.DictReader(file)
            for row in reader:
                cls(
                    name=row['name'],
                    price=cls.string_to_number(row['price']),
                    quantity=cls.string_to_number(row['quantity'])
                )

    @staticmethod
    def string_to_number(string: str) -> int:
        """Возвращает число из числа-строки."""
        if '.' in string:
            return int(float(string))
        return int(string)

    def __add__(self, other):
        """Сложение по количеству товара в магазине."""
        if not isinstance(other, Item):
            raise TypeError('Складывать можно только с Item или Phone')
        return self.quantity + other.quantity

    def __repr__(self) -> str:
        """Формальное представление объекта."""
        return f"Item('{self.__name}', {self.price}, {self.quantity})"

    def __str__(self) -> str:
        """Неформальное представление объекта."""
        return self.__name
