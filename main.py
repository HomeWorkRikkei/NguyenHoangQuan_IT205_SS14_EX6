grade_book = [
    {"id": "SV01", "name": "Nguyễn Văn A", "info": (8.5, 7.0)},
    {"id": "SV02", "name": "Trần Thị B", "info": (6.0, 9.0)}
]

def display_grades(book):
    print("\n--- BẢNG ĐIỂM HỌC SINH ---")
    print(f"{'Mã SV':<6} | {'Tên Học Sinh':<18} | {'Điểm Toán':<9} | {'Điểm Anh':<8} | ĐTB")
    print("-" * 65)
    for st in book:
        math, english = st["info"]
        dtb = (math + english) / 2
        print(f"{st['id']:<6} | {st['name']:<18} | {math:<9.1f} | {english:<8.1f} | {dtb:.2f}")
    print("-" * 65)

def add_student(book):
    student_id = input("Nhập mã học sinh mới: ").strip().upper()
    if any(st["id"] == student_id for st in book):
        print(f"Lỗi: Mã học sinh {student_id} đã tồn tại! Vui lòng nhập mã khác.")
        return
    
    name = input("Nhập tên học sinh: ").strip()
    try:
        math = float(input("Nhập điểm Toán: "))
        english = float(input("Nhập điểm Anh: "))
        book.append({"id": student_id, "name": name, "info": (math, english)})
        print(f"Thành công: Đã thêm học sinh {student_id} vào hệ thống!")
    except ValueError:
        print("Lỗi: Điểm số phải là một số thực hợp lệ.")

def update_scores(book):
    student_id = input("Nhập mã học sinh cần cập nhật: ").strip().upper()
    for st in book:
        if st["id"] == student_id:
            try:
                new_math = float(input("Nhập điểm Toán mới: "))
                new_english = float(input("Nhập điểm Anh mới: "))
                st["info"] = (new_math, new_english)  # Ghi đè tuple mới hoàn toàn
                print(f"Thành công: Đã cập nhật điểm cho học sinh {student_id}!")
                return
            except ValueError:
                print("Lỗi: Điểm số nhập vào không hợp lệ.")
                return
    print(f"Lỗi: Không tìm thấy mã học sinh {student_id}.")

def delete_student(book):
    student_id = input("Nhập mã học sinh cần xóa: ").strip().upper()
    for st in book:
        if st["id"] == student_id:
            book.remove(st)
            print(f"Thành công: Đã xóa hồ sơ học sinh {student_id} khỏi hệ thống!")
            return
    print(f"Lỗi: Không tìm thấy học sinh mang mã {student_id} để xóa.")

def main():
    while True:
        print("\n=== HỆ THỐNG QUẢN LÝ ĐIỂM SỐ ===")
        print("1. Xem bảng điểm học sinh\n2. Thêm hồ sơ học sinh mới\n3. Cập nhật điểm số\n4. Xóa hồ sơ học sinh\n5. Thoát chương trình")
        print("================================")
        choice = input("Chọn chức năng (1-5): ").strip()
        
        if choice == "1": display_grades(grade_book)
        elif choice == "2": add_student(grade_book)
        elif choice == "3": update_scores(grade_book)
        elif choice == "4": delete_student(grade_book)
        elif choice == "5":
            print("Cảm ơn bạn đã sử dụng hệ thống. Hẹn gặp lại!")
            break
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập từ 1 đến 5.")

if __name__ == "__main__":
    main()