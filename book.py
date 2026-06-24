from abc import ABC, abstractmethod


# ==================== ABSTRACTION ====================
class Entity(ABC):
    """Lớp cha trừu tượng áp dụng Abstraction"""

    @abstractmethod
    def show_info(self):
        pass


# ==================== BOOK CLASS ====================
class Book(Entity):
    def __init__(self, book_id: str, title: str, author: str, quantity: int):
        self.__id = book_id
        self.__title = title
        self.__author = author
        self.__quantity = quantity  # Encapsulation: không cho sửa trực tiếp

    # ---- Getters ----
    @property
    def id(self):
        return self.__id

    @property
    def title(self):
        return self.__title

    @property
    def author(self):
        return self.__author

    @property
    def quantity(self):
        return self.__quantity

    # ---- Borrow / Return (kiểm soát qua method) ----
    def borrow(self):
        if self.__quantity <= 0:
            raise ValueError("Sách đã hết, không thể mượn!")
        self.__quantity -= 1

    def return_book(self):
        self.__quantity += 1

    # ---- Polymorphism: show_info khác với Student ----
    def show_info(self):
        return f"{self.__id:<6} | {self.__title:<20} | {self.__author:<20} | SL: {self.__quantity}"

    def __str__(self):
        return self.show_info()
