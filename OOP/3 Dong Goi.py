"""
TỔNG HỢP KIẾN THỨC VỀ TÍNH ĐÓNG GÓI (ENCAPSULATION) TRONG PYTHON
"""

class TaiKhoanNganHang:
    def __init__(self, ten_chu_the, so_tai_khoan, so_du):
        self.ten_chu_the = ten_chu_the
        self._so_tai_khoan = so_tai_khoan
        self.__so_du = so_du

    def hien_thi_thong_tin(self):
        print(f"Chủ thẻ: {self.ten_chu_the} | STK: {self._so_tai_khoan}")
        print(f"Số dư hiện tại: {self.__so_du} VND")

    def __kiem_tra_gian_lan(self):
        print("[Hệ thống] Đang quét bảo mật nội bộ...")
        return True


    # CÁCH 1: GETTER & SETTER TRUYỀN THỐNG (Giống C++/Java)
    def get_so_du_truyen_thong(self):
        self.__kiem_tra_gian_lan()      # Gọi hàm private nội bộ
        return self.__so_du

    def set_so_du_truyen_thong(self, so_tien_moi):
        if so_tien_moi >= 0:
            self.__so_du = so_tien_moi
        else:
            print("Lỗi: Số dư không thể là số âm!")


    # CÁCH 2: DÙNG @property (CÁCH PYTHONIC - KHUYÊN DÙNG)
    @property
    def so_du_an_toan(self):
        """Hàm Getter: Trả về số dư"""
        return self.__so_du

    @so_du_an_toan.setter
    def so_du_an_toan(self, so_tien_moi):
        """Hàm Setter: Cho phép gán giá trị mới kèm theo điều kiện lọc"""
        if so_tien_moi >= 0:
            self.__so_du = so_tien_moi
        else:
            print("Lỗi Property: Không thể gán số dư âm!")



if __name__ == "__main__":
    print("--- KHỞI TẠO ĐỐI TƯỢNG ---")
    tk = TaiKhoanNganHang("Nguyễn Văn A", "123456789", 50000)
    tk.hien_thi_thong_tin()

    print("\n--- 1. KIỂM TRA TRUY CẬP BIẾN ---")
    print("Truy cập Public:", tk.ten_chu_the)           # Hợp lệ
    print("Truy cập Protected:", tk._so_tai_khoan)      # Hợp lệ (nhưng lập trình viên không nên làm vậy)
    
    try:
        print("Truy cập Private:", tk.__so_du)
    except AttributeError as e:
        print("Truy cập Private: BỊ CHẶN LỖI! ->", e)

    print("\n--- 2. KIỂM TRA GETTER/SETTER (CÁCH 1) ---")
    tk.set_so_du_truyen_thong(-100)                     # Bị chặn bởi điều kiện logic
    tk.set_so_du_truyen_thong(100000)
    print("Số dư sau khi set:", tk.get_so_du_truyen_thong())

    print("\n--- 3. KIỂM TRA @PROPERTY (CÁCH 2) ---")
    tk.so_du_an_toan = -500                             # Bị chặn bởi logic trong setter
    tk.so_du_an_toan = 500000
    print("Số dư property hiện tại:", tk.so_du_an_toan) # Tự động gọi Getter

    print("\n--- 4. NAME MANGLING (MẸO LÁCH LUẬT CỦA PYTHON) ---")
    # Python không giấu biến hoàn toàn, mà đổi tên nó thà   nh: _TenClass__TenBien
    # CHÚ Ý: Đây là mẹo để debug, tuyệt đối KHÔNG dùng trong dự án thực tế.
    print("Hack truy cập biến Private:", tk._TaiKhoanNganHang__so_du)