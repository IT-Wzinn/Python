# Tên tập tin chúng ta sẽ làm việc
file_name = "danh_sach_sinh_vien.txt"

# ==========================================
# BƯỚC 1: Dùng "w" (Write) để tạo mới và ghi dữ liệu ban đầu
# Lưu ý: w sẽ tạo file mới, hoặc xóa sạch file cũ nếu đã tồn tại
# ==========================================
with open(file_name, "w", encoding="utf-8") as file:
    file.write("1. Nguyễn Văn A - Kỹ thuật phần mềm\n")
    file.write("2. Trần Thị B - Trí tuệ nhân tạo\n")
print("[Thành công] Đã tạo file và ghi 2 sinh viên đầu tiên.")

# ==========================================
# BƯỚC 2: Dùng "r" (Read) để đọc toàn bộ nội dung file
# ==========================================
print("\n--- Nội dung file lần 1 ---")
with open(file_name, "r", encoding="utf-8") as file:
    noi_dung = file.read() # Đọc toàn bộ nội dung thành một chuỗi
    print(noi_dung, end="") # end="" để tránh in dư một dòng trống

# ==========================================
# BƯỚC 3: Dùng "a" (Append) để thêm dữ liệu vào cuối file
# ==========================================
with open(file_name, "a", encoding="utf-8") as file:
    file.write("3. Lê Văn C - Khoa học dữ liệu\n")
print("\n[Thành công] Đã cập nhật thêm 1 sinh viên vào cuối file.")

# ==========================================
# BƯỚC 4: Dùng "r" (Read) và vòng lặp để đọc từng dòng
# Cách này rất hữu ích khi file có dung lượng lớn (vài GB)
# ==========================================
print("\n--- Danh sách sinh viên sau khi cập nhật ---")
with open(file_name, "r", encoding="utf-8") as file:
    for dong in file:
        print(dong.strip()) # strip() giúp xóa ký tự xuống dòng (\n) ở cuối mỗi dòng