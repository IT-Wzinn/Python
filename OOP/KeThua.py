"""
TỔNG HỢP KIẾN THỨC VỀ TÍNH KẾ THỪA (INHERITANCE) TRONG PYTHON
"""

# 1. LỚP CHA (PARENT CLASS / BASE CLASS)
class NhanVien:
    def __init__(self, ma_nv, ten, luong_co_ban):
        self.ma_nv = ma_nv
        self.ten = ten
        self.luong_co_ban = luong_co_ban

    def tinh_luong(self):
        """Phương thức mặc định tính lương cho nhân viên bình thường"""
        return self.luong_co_ban

    def hien_thi_thong_tin(self):
        # Dấu phẩy trong {:,} giúp format số tiền có dấu phẩy phân cách hàng nghìn
        print(f"[{self.ma_nv}] Nhân viên: {self.ten} | Lương: {self.tinh_luong():,} VND")


# 2. LỚP CON (CHILD CLASS) - Kế thừa từ NhanVien
class LapTrinhVien(NhanVien):
    def __init__(self, ma_nv, ten, luong_co_ban, ngon_ngu_chinh, tien_thuong_du_an):
        # Dùng hàm super() để gọi hàm __init__ của lớp cha.
        # Giúp gán ma_nv, ten, luong_co_ban mà không cần phải viết lại: self.ten = ten...
        super().__init__(ma_nv, ten, luong_co_ban)
        
        # Thêm các thuộc tính riêng chỉ lớp Lập trình viên mới có
        self.ngon_ngu_chinh = ngon_ngu_chinh
        self.tien_thuong_du_an = tien_thuong_du_an

    # METHOD OVERRIDING (GHI ĐÈ PHƯƠNG THỨC)
    # Viết lại hàm tinh_luong của lớp cha để phù hợp với logic của Lập trình viên
    def tinh_luong(self):
        return self.luong_co_ban + self.tien_thuong_du_an

    # Ghi đè hàm hiển thị và định dạng lại chuỗi in ra
    def hien_thi_thong_tin(self):
        print(f"[{self.ma_nv}] Lập trình viên ({self.ngon_ngu_chinh}): {self.ten} | Lương tổng: {self.tinh_luong():,} VND")


# 3. LỚP CON THỨ HAI - Kế thừa và mở rộng tính năng
class QuanLy(NhanVien):
    def __init__(self, ma_nv, ten, luong_co_ban, phu_cap_chuc_vu):
        super().__init__(ma_nv, ten, luong_co_ban)
        self.phu_cap_chuc_vu = phu_cap_chuc_vu
        self.danh_sach_nhan_su = [] # Quản lý danh sách nhân viên cấp dưới

    def them_nhan_su(self, nhan_vien):
        """Phương thức mới hoàn toàn, chỉ Quản lý mới có"""
        self.danh_sach_nhan_su.append(nhan_vien)

    def tinh_luong(self):
        return self.luong_co_ban + self.phu_cap_chuc_vu

    def hien_thi_thong_tin(self):
        # Gọi lại hàm hien_thi_thong_tin gốc của lớp cha thay vì viết lại toàn bộ
        super().hien_thi_thong_tin() 
        # Mở rộng thêm dòng in ra số lượng nhân sự đang quản lý
        print(f"   -> Đang quản lý {len(self.danh_sach_nhan_su)} nhân sự.")



if __name__ == "__main__":
    print("--- 1. TẠO ĐỐI TƯỢNG TỪ LỚP CHA ---")
    nv_thuong = NhanVien("NV01", "Nguyễn Văn A", 10000000)
    nv_thuong.hien_thi_thong_tin()

    print("\n--- 2. TẠO ĐỐI TƯỢNG TỪ LỚP CON (LẬP TRÌNH VIÊN) ---")
    # Lập trình viên sử dụng các hàm đã bị ghi đè (overriding)
    ltv = LapTrinhVien("DEV01", "Trần Thị B", 15000000, "Python & C++", 5000000)
    ltv.hien_thi_thong_tin() 

    print("\n--- 3. TẠO ĐỐI TƯỢNG TỪ LỚP CON (QUẢN LÝ) ---")
    # Quản lý sử dụng hàm super() để in thông tin và gọi hàm mở rộng (them_nhan_su)
    ql = QuanLy("MGR01", "Lê Văn C", 20000000, 8000000)
    ql.them_nhan_su(nv_thuong)
    ql.them_nhan_su(ltv)
    ql.hien_thi_thong_tin()

    print("\n--- 4. KIỂM TRA MỐI QUAN HỆ KẾ THỪA (Built-in functions) ---")
    # isinstance(): Kiểm tra xem một đối tượng có thuộc một Lớp cụ thể không
    print("ltv có phải là LapTrinhVien không? ->", isinstance(ltv, LapTrinhVien)) # True
    print("ltv có phải là NhanVien không?    ->", isinstance(ltv, NhanVien))       # True (Vì LTV kế thừa từ NhanVien)
    
    # issubclass(): Kiểm tra xem một Lớp có kế thừa từ Lớp khác không
    print("LapTrinhVien có kế thừa NhanVien không? ->", issubclass(LapTrinhVien, NhanVien)) # True