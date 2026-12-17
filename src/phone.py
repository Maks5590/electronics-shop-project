from src.item import Item


class Phone(Item):
    """Класс для представления телефона в магазине."""

    def __init__(self, name: str, price: float, quantity: int, number_of_sim: int) -> None:
        """Создание экземпляра класса Phone."""
        super().__init__(name, price, quantity)
        self.number_of_sim = number_of_sim

    @property
    def number_of_sim(self):
        """Геттер для количества SIM-карт."""
        return self.__number_of_sim

    @number_of_sim.setter
    def number_of_sim(self, value):
        """Сеттер с проверкой: целое и больше нуля."""
        if isinstance(value, int) and value > 0:
            self.__number_of_sim = value
        else:
            raise ValueError('Количество физических SIM-карт должно быть целым числом больше нуля.')

    def __repr__(self) -> str:
        """Формальное представление объекта."""
        return f"Phone('{self.name}', {self.price}, {self.quantity}, {self.number_of_sim})"
