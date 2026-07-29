n = int(input("- Nhập số lượng khoản chi: "))
danh_sach_chi = []

for i in range(n):
    chuoi = input(f"- Nhập khoản chi thứ {i + 1}: ")
    tam = chuoi.split(",")

    ten = tam[0].strip()
    so_tien = int(tam[1].strip())
    danh_muc = tam[2].strip()

    danh_sach_chi.append((ten, so_tien, danh_muc))

print("- Danh sách các khoản chi:")

for khoan_chi in danh_sach_chi:
    print(khoan_chi)

tong_tien = 0

for khoan_chi in danh_sach_chi:
    tong_tien += khoan_chi[1]

print(f"- Tổng chi tiêu: {tong_tien} VNĐ")

cac_danh_muc = []

for khoan_chi in danh_sach_chi:
    if khoan_chi[2] not in cac_danh_muc:
        cac_danh_muc.append(khoan_chi[2])

print("- Thống kê theo danh mục:")

for danh_muc in cac_danh_muc:
    so_khoan = 0
    tong_danh_muc = 0

    for khoan_chi in danh_sach_chi:
        if khoan_chi[2] == danh_muc:
            so_khoan += 1
            tong_danh_muc += khoan_chi[1]

    print(f"{danh_muc}:")
    print(f"- Số khoản chi: {so_khoan}")
    print(f"- Tổng tiền: {tong_danh_muc} VNĐ")

if tong_tien > 5000000:
    print("- Tổng chi tiêu vượt quá 5.000.000 VNĐ")

if len(danh_sach_chi) > 0:
    lon_nhat = danh_sach_chi[0]

    for khoan_chi in danh_sach_chi:
        if khoan_chi[1] > lon_nhat[1]:
            lon_nhat = khoan_chi

    print(f"- Khoản chi có số tiền lớn nhất: {lon_nhat}")