"""
TỔNG HỢP KIẾN THỨC VỀ TÍNH TRỪU TƯỢNG (ABSTRACTION) TRONG PYTHON
"""
# Import module abc để sử dụng tính năng Trừu tượng
from abc import ABC, abstractmethod

# ==========================================
# 1. LỚP TRỪU TƯỢNG (ABSTRACT CLASS)
# Bắt buộc phải kế thừa từ class ABC (Abstract Base Class)
# ==========================================
class HinhThucThanhToan(ABC):
    
    def __init__(self, so_tien):
        self.so_tien = so_tien

    # PHƯƠNG THỨC BÌNH THƯỜNG (CONCRETE METHOD)
    # Lớp con có thể dùng lại ngay mà không cần viết lại mã.
    def in_bien_lai(self):
        print(f"[*] Hóa đơn thanh toán: {self.so_tien:,} VND")

    # PHƯƠNG THỨC TRỪU TƯỢNG (ABSTRACT METHOD)
    # Chỉ định nghĩa "Tên hàm", không có nội dung thực thi (dùng từ khóa pass).
    # ÉP BUỘC các lớp con phải tự định nghĩa lại hàm này theo cách riêng của chúng.
    @abstractmethod
    def xu_ly_thanh_toan(self):
        pass


# ==========================================
# 2. CÁC LỚP CON KẾ THỪA LỚP TRỪU TƯỢNG
# ==========================================
class ThanhToanTienMat(HinhThucThanhToan):
    # Lớp này TUÂN THỦ LUẬT: Đã ghi đè hàm xu_ly_thanh_toan
    def xu_ly_thanh_toan(self):
        print(f"[Tiền Mặt] Đang thu {self.so_tien:,} VND tiền mặt từ khách hàng...")


class ThanhToanTheNganHang(HinhThucThanhToan):
    # Lớp này TUÂN THỦ LUẬT: Đã ghi đè hàm xu_ly_thanh_toan
    def xu_ly_thanh_toan(self):
        print(f"[Thẻ Ngân Hàng] Đang kết nối máy POS để trừ {self.so_tien:,} VND...")


class ThanhToanLoi(HinhThucThanhToan):
    # Lớp này PHẠM LUẬT: QUÊN không ghi đè hàm xu_ly_thanh_toan
    # Python sẽ đánh giá lớp này cũng là Lớp trừu tượng.
    def phuong_thuc_khac(self):
        print("Lớp này bị thiếu abstract method.")


# ==========================================
# TEST THỰC TẾ (CHẠY CÁC TRƯỜNG HỢP)
# ==========================================
if __name__ == "__main__":
    print("--- 1. TẠO ĐỐI TƯỢNG TỪ LỚP CON HỢP LỆ ---")
    tm = ThanhToanTienMat(500000)
    tm.xu_ly_thanh_toan()
    tm.in_bien_lai() # Tái sử dụng hàm bình thường của lớp cha

    the = ThanhToanTheNganHang(1500000)
    the.xu_ly_thanh_toan()
    the.in_bien_lai()


    print("\n--- 2. LỖI: CỐ TÌNH KHỞI TẠO LỚP TRỪU TƯỢNG ---")
    try:
        # Cố gắng tạo đối tượng trực tiếp từ class cha (HinhThucThanhToan)
        thanh_toan_chung = HinhThucThanhToan(100)
    except TypeError as e:
        print("❌ BỊ CHẶN: Không thể tạo đối tượng từ Lớp trừu tượng!")
        print("   Chi tiết lỗi Python:", e)


    print("\n--- 3. LỖI: CỐ TÌNH KHỞI TẠO LỚP CON QUÊN GHI ĐÈ ---")
    try:
        # Cố gắng tạo đối tượng từ class con (ThanhToanLoi) bị thiếu hàm
        thanh_toan_loi = ThanhToanLoi(100)
    except TypeError as e:
        print("❌ BỊ CHẶN: Lớp con chưa triển khai phương thức trừu tượng!")
        print("   Chi tiết lỗi Python:", e)