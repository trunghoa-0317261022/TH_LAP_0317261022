# nhap lieu

vnm = [68000, 68500, 0, 69000, 70000] # Phiên thứ 3 bị lỗi bằng 0

vnm[2] = 68200  # Sửa lỗi bằng cách mutability
vnm[-2:] = [69500, 71000] # cập nhật 2 số liệu cuối bằng slicing Assignment.
muc_tieu = 70000
phien_cuoi = vnm[-1]  # giá trị của phiên cuối cùng

print("\n============================================")

print(f"\nGia trị sau khi sửa lỗi: {vnm}")
if phien_cuoi >= muc_tieu:
    print("CẢNH BÁO: Giá đã đạt mục tiêu Chốt lời!")
else:
    print("Tiếp tục nắm giữ")

print("\n============================================")