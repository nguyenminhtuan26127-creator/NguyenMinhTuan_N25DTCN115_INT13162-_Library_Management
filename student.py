from abc import abstractmethod
from book import Entity


# ==================== INHERITANCE ====================
class Person(Entity):
    """Lớp cha dùng Inheritance"""

    def __init__(self, person_id: str, name: str):
        self._id = person_id
        self._name = name

    @property
    def id(self):
        return self._id

    @property
    def name(self):
        return self._name

    @abstractmethod
    def show_info(self):
        pass


# ==================== STUDENT CLASS ====================
class Student(Person):
    def __init__(self, student_id: str, name: str, class_name: str):
        super().__init__(student_id, name)   # Kế thừa từ Person
        self.__class_name = class_name

    @property
    def class_name(self):
        return self.__class_name

    # ---- Polymorphism: show_info khác với Book ----
    def show_info(self):
        return f"{self._id:<8} | {self._name:<20} | Lớp: {self.__class_name}"

    def __str__(self):
        return self.show_info()
