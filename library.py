from book import Book
from student import Student


class Library:
    """Lớp quản lý toàn bộ thư viện"""

    def __init__(self):
        self.__books: list[Book] = []
        self.__students: list[Student] = []
        # Lưu lịch sử mượn: {(student_id, book_id): số lần}
        self.__borrow_records: dict = {}

    # ================================================================
    #  BOOK MANAGEMENT
    # ================================================================

    def add_book(self, book: Book):
        for b in self.__books:
            if b.id == book.id:
                raise ValueError(f"Mã sách '{book.id}' đã tồn tại!")
        self.__books.append(book)
        print(f"✅ Đã thêm sách: {book.title}")

    def view_books(self):
        if not self.__books:
            print("📭 Danh sách sách trống.")
            return
        print("\n" + "=" * 60)
        print(f"{'MÃ':<6} | {'TÊN SÁCH':<20} | {'TÁC GIẢ':<20} | SL")
        print("=" * 60)
        for b in self.__books:
            print(b.show_info())
        print("=" * 60)

    def search_book(self, book_id: str) -> Book:
        for b in self.__books:
            if b.id.lower() == book_id.lower():
                return b
        return None

    def delete_book(self, book_id: str):
        book = self.search_book(book_id)
        if not book:
            raise KeyError(f"Không tìm thấy sách có mã '{book_id}'!")
        self.__books.remove(book)
        print(f"🗑️  Đã xóa sách: {book.title}")

    # ================================================================
    #  STUDENT MANAGEMENT
    # ================================================================

    def add_student(self, student: Student):
        for s in self.__students:
            if s.id == student.id:
                raise ValueError(f"Mã sinh viên '{student.id}' đã tồn tại!")
        self.__students.append(student)
        print(f"✅ Đã thêm sinh viên: {student.name}")

    def view_students(self):
        if not self.__students:
            print("📭 Danh sách sinh viên trống.")
            return
        print("\n" + "=" * 55)
        print(f"{'MÃ SV':<8} | {'HỌ TÊN':<20} | LỚP")
        print("=" * 55)
        for s in self.__students:
            print(s.show_info())
        print("=" * 55)

    def search_student(self, student_id: str) -> Student:
        for s in self.__students:
            if s.id.lower() == student_id.lower():
                return s
        return None

    def delete_student(self, student_id: str):
        student = self.search_student(student_id)
        if not student:
            raise KeyError(f"Không tìm thấy sinh viên có mã '{student_id}'!")
        self.__students.remove(student)
        print(f"🗑️  Đã xóa sinh viên: {student.name}")

    # ================================================================
    #  BORROW & RETURN
    # ================================================================

    def borrow_book(self, student_id: str, book_id: str):
        student = self.search_student(student_id)
        if not student:
            raise KeyError(f"Không tìm thấy sinh viên có mã '{student_id}'!")

        book = self.search_book(book_id)
        if not book:
            raise KeyError(f"Không tìm thấy sách có mã '{book_id}'!")

        book.borrow()  # Có thể raise ValueError nếu hết sách
        key = (student_id, book_id)
        self.__borrow_records[key] = self.__borrow_records.get(key, 0) + 1
        print(f"📖 {student.name} đã mượn sách '{book.title}'. Còn lại: {book.quantity}")

    def return_book(self, student_id: str, book_id: str):
        student = self.search_student(student_id)
        if not student:
            raise KeyError(f"Không tìm thấy sinh viên có mã '{student_id}'!")

        book = self.search_book(book_id)
        if not book:
            raise KeyError(f"Không tìm thấy sách có mã '{book_id}'!")

        key = (student_id, book_id)
        if self.__borrow_records.get(key, 0) <= 0:
            raise ValueError(f"Sinh viên '{student.name}' chưa mượn sách '{book.title}'!")

        book.return_book()
        self.__borrow_records[key] -= 1
        print(f"✅ {student.name} đã trả sách '{book.title}'. Còn lại: {book.quantity}")
