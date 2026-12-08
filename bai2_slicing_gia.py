# nhap lieu

vic = [42000, 42500, 41800, 43000, 43500, 44000, 43800, 44500, 45000, 46000]

phien_dau = vic[0:4]  # gia tri cua 4 phien dau 
phien_cuoi = vic[-4:]  # gia tri cua 4 phien cuoi
phien_chan = vic[::2]  # gia tri cua cac phien chan

tb_cuoi = sum(phien_cuoi) / len(phien_cuoi)  # tinh trung binh cua 4 phien cuoi
tb = sum(vic) / len(vic)  # tinh trung binh cua tat ca cac phien

print("\n============================================")

print(f"\nGia tri cua 4 phien dau: {phien_dau}")
print(f"Gia tri cua 4 phien cuoi: {phien_cuoi}")
print(f"Gia tri cua cac phien chan: {phien_chan}")
if tb_cuoi > tb:
    print(f"Tb 4 phien cuoi lon hon tb cac phien la {tb_cuoi:.2f}")
elif tb_cuoi < tb:
    print(f"Tb 4 phien cuoi nho hon tb cac phien la {tb:.2f}")

print("\n============================================")