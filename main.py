import sys
import os

# Đảm bảo import được các module trong cùng thư mục
sys.path.insert(0, os.path.dirname(__file__))

from book import Book
from student import Student
from library import Library


# ================================================================
#  HELPER: Nhập số nguyên có kiểm tra ngoại lệ
# ================================================================
def input_int(prompt: str, min_val: int = None) -> int:
    while True:
        try:
            value = int(input(prompt).strip())
            if min_val is not None and value < min_val:
                print(f"⚠️  Giá trị phải >= {min_val}. Vui lòng nhập lại.")
                continue
            return value
        except ValueError:
            print("⚠️  Dữ liệu không hợp lệ. Vui lòng nhập số nguyên.")


def input_str(prompt: str) -> str:
    while True:
        value = input(prompt).strip()
        if value:
            return value
        print("⚠️  Không được để trống. Vui lòng nhập lại.")


# ================================================================
#  MENU HANDLERS
# ================================================================

def handle_add_book(lib: Library):
    print("\n--- THÊM SÁCH ---")
    book_id = input_str("Mã sách      : ")
    title   = input_str("Tên sách     : ")
    author  = input_str("Tác giả      : ")
    qty     = input_int("Số lượng     : ", min_val=0)
    try:
        lib.add_book(Book(book_id, title, author, qty))
    except ValueError as e:
        print(f"❌ {e}")


def handle_view_books(lib: Library):
    print("\n--- DANH SÁCH SÁCH ---")
    lib.view_books()


def handle_search_book(lib: Library):
    print("\n--- TÌM KIẾM SÁCH ---")
    book_id = input_str("Nhập mã sách : ")
    book = lib.search_book(book_id)
    if book:
        print("✅ Đã tìm thấy sách:")
        print(book.show_info())
    else:
        print(f"❌ Không tìm thấy sách có mã '{book_id}'!")


def handle_delete_book(lib: Library):
    print("\n--- XÓA SÁCH ---")
    book_id = input_str("Nhập mã sách cần xóa : ")
    try:
        lib.delete_book(book_id)
    except KeyError as e:
        print(f"❌ {e}")


def handle_add_student(lib: Library):
    print("\n--- THÊM SINH VIÊN ---")
    sid        = input_str("Mã sinh viên : ")
    name       = input_str("Họ tên       : ")
    class_name = input_str("Lớp          : ")
    try:
        lib.add_student(Student(sid, name, class_name))
    except ValueError as e:
        print(f"❌ {e}")


def handle_view_students(lib: Library):
    print("\n--- DANH SÁCH SINH VIÊN ---")
    lib.view_students()


def handle_search_student(lib: Library):
    print("\n--- TÌM KIẾM SINH VIÊN ---")
    sid = input_str("Nhập mã sinh viên : ")
    student = lib.search_student(sid)
    if student:
        print("✅ Đã tìm thấy sinh viên:")
        print(student.show_info())
    else:
        print(f"❌ Không tìm thấy sinh viên có mã '{sid}'!")


def handle_delete_student(lib: Library):
    print("\n--- XÓA SINH VIÊN ---")
    sid = input_str("Nhập mã sinh viên cần xóa : ")
    try:
        lib.delete_student(sid)
    except KeyError as e:
        print(f"❌ {e}")


def handle_borrow_book(lib: Library):
    print("\n--- MƯỢN SÁCH ---")
    sid     = input_str("Mã sinh viên : ")
    book_id = input_str("Mã sách      : ")
    try:
        lib.borrow_book(sid, book_id)
    except (KeyError, ValueError) as e:
        print(f"❌ {e}")


def handle_return_book(lib: Library):
    print("\n--- TRẢ SÁCH ---")
    sid     = input_str("Mã sinh viên : ")
    book_id = input_str("Mã sách      : ")
    try:
        lib.return_book(sid, book_id)
    except (KeyError, ValueError) as e:
        print(f"❌ {e}")


# ================================================================
#  MAIN MENU
# ================================================================

MENU = """
========== LIBRARY MANAGEMENT ==========
  1.  Add Book
  2.  View Books
  3.  Search Book
  4.  Delete Book
  5.  Add Student
  6.  View Students
  7.  Search Student
  8.  Delete Student
  9.  Borrow Book
  10. Return Book
  0.  Exit
=========================================
"""

HANDLERS = {
    "1":  handle_add_book,
    "2":  handle_view_books,
    "3":  handle_search_book,
    "4":  handle_delete_book,
    "5":  handle_add_student,
    "6":  handle_view_students,
    "7":  handle_search_student,
    "8":  handle_delete_student,
    "9":  handle_borrow_book,
    "10": handle_return_book,
}


def main():
    lib = Library()

    # Dữ liệu mẫu
    lib.add_book(Book("B01", "Python Basic", "Nguyễn Văn A", 10))
    lib.add_book(Book("B02", "OOP Python",   "Trần Văn B",   5))
    lib.add_student(Student("SV001", "Lê Thị C", "CNTT1"))

    while True:
        print(MENU)
        choice = input("👉 Chọn chức năng: ").strip()

        if choice == "0":
            print("👋 Tạm biệt! Hẹn gặp lại.")
            break
        elif choice in HANDLERS:
            HANDLERS[choice](lib)
        else:
            print("⚠️  Lựa chọn không hợp lệ. Vui lòng chọn từ 0 đến 10.")

        input("\n[Nhấn Enter để tiếp tục...]")


if __name__ == "__main__":
    main()
