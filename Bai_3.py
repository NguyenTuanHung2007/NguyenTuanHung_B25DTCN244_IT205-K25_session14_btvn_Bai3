students = [
    {
        "student_id": "RA001",
        "name": "Nguyễn Văn A",
        "math_score": 8.5,
        "english_score": 7.0
    },
    {
        "student_id": "RA002",
        "name": "Trần Thị B",
        "math_score": 9.0,
        "english_score": 9.5
    }
]

def validate_score(score_input):
    is_float = True
    dot_count = 0
    if not score_input:
        return False
    for char in score_input:
        if char == ".":
            dot_count += 1
        elif not ("0" <= char <= "9"):
            is_float = False
            break
    if is_float and dot_count <= 1:
        score = float(score_input)
        if 0 <= score <= 10:
            return True
    return False

def find_student_by_id(student_list, student_id):
    for student in student_list:
        if student["student_id"] == student_id:
            return student
    return None

def get_rank(average_score):
    if average_score >= 8.0:
        return "Giỏi"
    elif average_score >= 6.5:
        return "Khá"
    elif average_score >= 5.0:
        return "Trung bình"
    else:
        return "Yếu"

def display_students(student_list):
    if not student_list:
        print("Danh sách học viên hiện đang trống")
    else:
        print("Danh sách học viên:")
        for i, s in enumerate(student_list, 1):
            print(f"{i}. Mã: {s['student_id']} | Tên: {s['name']} | Toán: {s['math_score']} | Anh: {s['english_score']}")

def add_student(student_list):
    while True:
        s_id = input("Nhập mã học viên: ").strip().upper()
        if not s_id:
            continue
        if find_student_by_id(student_list, s_id):
            print("Mã học viên đã tồn tại, vui lòng nhập mã khác")
        else:
            break
            
    while True:
        name = input("Nhập tên học viên: ").strip().title()
        if name:
            break

    while True:
        math_input = input("Nhập điểm Toán: ")
        if validate_score(math_input):
            math_score = float(math_input)
            break
        print("Điểm không hợp lệ, phải là số từ 0 đến 10")

    while True:
        eng_input = input("Nhập điểm Anh: ")
        if validate_score(eng_input):
            eng_score = float(eng_input)
            break
        print("Điểm không hợp lệ, phải là số từ 0 đến 10")

    new_student = {
        "student_id": s_id,
        "name": name,
        "math_score": math_score,
        "english_score": eng_score
    }
    student_list.append(new_student)
    print("Thêm học viên thành công")

def update_score(student_list):
    s_id = input("Nhập mã học viên cần cập nhật: ").strip().upper()
    student = find_student_by_id(student_list, s_id)
    if not student:
        print(f"Không tìm thấy học viên mang mã {s_id}")
    else:
        while True:
            math_input = input("Nhập điểm Toán mới: ")
            if validate_score(math_input):
                student["math_score"] = float(math_input)
                break
            print("Điểm không hợp lệ, phải là số từ 0 đến 10")

        while True:
            eng_input = input("Nhập điểm Anh mới: ")
            if validate_score(eng_input):
                student["english_score"] = float(eng_input)
                break
            print("Điểm không hợp lệ, phải là số từ 0 đến 10")
        print("Cập nhật điểm thành công")

def evaluate_students(student_list):
    if not student_list:
        print("Danh sách học viên hiện đang trống")
    else:
        print("Đánh giá học lực toàn bộ học viên:")
        for s in student_list:
            avg = (s["math_score"] + s["english_score"]) / 2
            rank = get_rank(avg)
            print(f"Mã: {s['student_id']} | Tên: {s['name']} | ĐTB: {avg} | Xếp loại: {rank}")

while True:
    print("\n===== HỆ THỐNG QUẢN LÝ ĐIỂM THI RIKKEI ACADEMY =====")
    print("1. Hiển thị danh sách học viên")
    print("2. Thêm học viên mới")
    print("3. Cập nhật điểm thi theo mã học viên")
    print("4. Đánh giá học lực của toàn bộ học viên")
    print("5. Thoát chương trình")
    
    choice = input("Nhập lựa chọn của bạn (1-5): ")
    
    if choice == "1":
        display_students(students)
    elif choice == "2":
        add_student(students)
    elif choice == "3":
        update_score(students)
    elif choice == "4":
        evaluate_students(students)
    elif choice == "5":
        print("Cảm ơn bạn đã sử dụng hệ thống")
        break
    else:
        print("Lựa chọn không hợp lệ, vui lòng nhập lại")