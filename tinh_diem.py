# Chuong trinh tinh tong diem xet tuyen dai hoc
print("=== TINH DIEM XET TUYEN KMA ===")

toan = float(input("Nhap diem mon Toan: "))
ly = float(input("Nhap diem mon Ly: "))
mon_3 = float(input("Nhap diem mon thu 3 (Hoa/Anh/Tin): "))

tong_diem = toan + ly + mon_3
print(f"Tong diem 3 mon cua ban la: {tong_diem:.2f}")

if tong_diem >= 24.63:
    print("Chuc mung! Ban vuot muc diem chuan nam 2026 (24.63).")
else:
    print("Hay co gang on luyen them nhe!")