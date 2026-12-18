import csv


class InstantiateCSVError(Exception):
    """Custom exception for corrupted CSV file."""
    pass


class Item:
    """Class for representing a product in the store."""
    pay_rate = 1.0
    all = []

    def __init__(self, name: str, price: float, quantity: int) -> None:
        """Create an instance of the Item class."""
        self.__name = name
        self.price = price
        self.quantity = quantity
        Item.all.append(self)

    @property
    def name(self):
        """Getter for the private name attribute."""
        return self.__name

    @name.setter
    def name(self, value: str):
        """Setter that trims the name to 10 characters."""
        if len(value) <= 10:
            self.__name = value
        else:
            self.__name = value[:10]

    def calculate_total_price(self) -> float:
        """Total price of the product."""
        return self.price * self.quantity

    def apply_discount(self) -> None:
        """Apply the discount."""
        self.price = self.price * self.pay_rate

    @classmethod
    def instantiate_from_csv(cls, path='src/items.csv'):
        """Initialize instances from a CSV file by path."""
        try:
            cls.all = []
            with open(path, 'r', encoding='windows-1251') as file:
                reader = csv.DictReader(file)
                for row in reader:
                    cls(
                        name=row['name'],
                        price=cls.string_to_number(row['price']),
                        quantity=cls.string_to_number(row['quantity'])
                    )
        except FileNotFoundError:
            raise FileNotFoundError('Отсутствует файл item.csv')
        except KeyError:
            raise InstantiateCSVError('Файл item.csv поврежден')

    @staticmethod
    def string_to_number(string: str) -> int:
        """Return a number from a number-string."""
        if '.' in string:
            return int(float(string))
        return int(string)

    def __add__(self, other):
        """Addition by quantity in the store."""
        if not isinstance(other, Item):
            raise TypeError('Can only add Item or Phone')
        return self.quantity + other.quantity

    def __repr__(self) -> str:
        """Formal representation of the object."""
        return f"Item('{self.__name}', {self.price}, {self.quantity})"

    def __str__(self) -> str:
        """Informal representation of the object."""
        return self.__name
