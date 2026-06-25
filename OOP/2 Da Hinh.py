"""
TỔNG HỢP KIẾN THỨC VỀ TÍNH ĐA HÌNH (POLYMORPHISM) TRONG PYTHON
"""

# ==========================================
# 1. ĐA HÌNH QUA DUCK TYPING (Phong cách đặc trưng của Python)
# "Nếu nó đi như vịt và kêu như vịt, thì nó là một con vịt"
# Hàm không cần biết chính xác kiểu dữ liệu (Class) là gì, chỉ cần đối tượng có phương thức tương ứng.
# ==========================================
class Vit:
    def phat_am(self):
        return "Quáp quáp!"

class Cho:
    def phat_am(self):
        return "Gâu gâu!"

class Meo:
    def phat_am(self):
        return "Meo meo!"

# Hàm này nhận vào bất kỳ đối tượng nào. 
# Nó không quan tâm đối tượng là con gì, miễn là đối tượng đó có hàm phat_am()
def tao_am_thanh(dong_vat):
    print(dong_vat.phat_am())


# ==========================================
# 2. ĐA HÌNH QUA GHI ĐÈ PHƯƠNG THỨC (METHOD OVERRIDING)
# Các lớp con cùng kế thừa từ một lớp cha, nhưng triển khai lại cùng một phương thức theo cách riêng.
# ==========================================
class HinhHoc:
    def tinh_dien_tich(self):
        # Lớp cha chỉ định nghĩa cái khung (interface)
        pass 

class HinhVuong(HinhHoc):
    def __init__(self, canh):
        self.canh = canh
    
    # Ghi đè cách tính diện tích riêng của Hình Vuông
    def tinh_dien_tich(self):
        return self.canh * self.canh

class HinhTron(HinhHoc):
    def __init__(self, ban_kinh):
        self.ban_kinh = ban_kinh
    
    # Ghi đè cách tính diện tích riêng của Hình Tròn
    def tinh_dien_tich(self):
        return 3.14 * (self.ban_kinh ** 2)


# ==========================================
# 3. ĐA HÌNH QUA NẠP CHỒNG TOÁN TỬ (OPERATOR OVERLOADING)
# Thay đổi cách hoạt động của các toán tử (+, -, *, /) đối với các đối tượng do người dùng tự định nghĩa.
# ==========================================
class Diem2D:
    def __init__(self, x, y):
        self.x = x
        self.y = y

    # Magic Method __add__: Định nghĩa lại phép cộng (+) cho 2 đối tượng Diem2D
    def __add__(self, other):
        toado_x_moi = self.x + other.x
        toado_y_moi = self.y + other.y
        return Diem2D(toado_x_moi, toado_y_moi)

    # Magic Method __str__: Định nghĩa cách đối tượng in ra dạng chuỗi
    def __str__(self):
        return f"Tọa độ: ({self.x}, {self.y})"


# ==========================================
# TEST THỰC TẾ (CHẠY CÁC TRƯỜNG HỢP)
# ==========================================
if __name__ == "__main__":
    print("--- 1. TEST DUCK TYPING ---")
    vit = Vit()
    cho = Cho()
    meo = Meo()
    
    # Cùng gọi một hàm nhưng cho ra kết quả khác nhau tùy vào đối tượng
    tao_am_thanh(vit)  # Output: Quáp quáp!
    tao_am_thanh(cho)  # Output: Gâu gâu!
    tao_am_thanh(meo)  # Output: Meo meo!


    print("\n--- 2. TEST GHI ĐÈ PHƯƠNG THỨC (OVERRIDING) ---")
    danh_sach_hinh = [HinhVuong(4), HinhTron(3)]
    
    # Vòng lặp không cần kiểm tra if/else xem nó là hình gì.
    # Nó cứ gọi tinh_dien_tich(), đối tượng tự biết phải tính theo cách nào.
    for hinh in danh_sach_hinh:
        print(f"Diện tích: {hinh.tinh_dien_tich()}")


    print("\n--- 3. TEST NẠP CHỒNG TOÁN TỬ (OPERATOR OVERLOADING) ---")
    diem_A = Diem2D(1, 2)
    diem_B = Diem2D(3, 4)
    
    # Nhờ hàm __add__, ta có thể dùng dấu '+' trực tiếp trên 2 Object
    diem_C = diem_A + diem_B 
    
    # Nhờ hàm __str__, hàm print() tự động in ra chuỗi đẹp mắt thay vì in ra mã nhị phân bộ nhớ
    print(diem_A)
    print(diem_B)
    print("Kết quả A + B ->", diem_C)