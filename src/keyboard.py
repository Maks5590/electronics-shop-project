from src.item import Item


class LanguageMixin:
    """Mixin for language switching (EN/RU only)."""

    @property
    def language(self):
        """Getter for language."""
        return self.__language

    def change_lang(self):
        """Switch between EN and RU."""
        if self.__language == 'EN':
            self.__language = 'RU'
        else:
            self.__language = 'EN'


class Keyboard(LanguageMixin, Item):
    """Class for keyboard product."""

    def __init__(self, name: str, price: float, quantity: int) -> None:
        """Create a Keyboard instance."""
        super().__init__(name, price, quantity)
        self.__language = 'EN'

    def __repr__(self):
        """Formal representation."""
        return f"Keyboard('{self.name}', {self.price}, {self.quantity})"
