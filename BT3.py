print("=== HỆ THỐNG TIẾP NHẬN BỆNH NHÂN ===")

# Nhập thông tin
ho_ten = input("Nhập họ và tên bệnh nhân: ")
ma_benh_an = input("Nhập mã bệnh án: ")
khoa_phong = input("Nhập khoa/phòng khám: ")

# Hiển thị phiếu khám
print("\n=== PHIẾU KHÁM BỆNH ĐIỆN TỬ ===")
print(f"Bệnh nhân: {ho_ten} - MÃ BA: {ma_benh_an} - Chuyển tới: {khoa_phong}")
print("=================================")
print("Tiếp nhận bệnh nhân thành công!")