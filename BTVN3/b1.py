chuoi = input("- Nhập chuỗi vào đây: ")

# kiểm tra khoảng trống trên string, nếu có thì nhập lại

while " " in chuoi:
    chuoi = input("- Chuỗi nhập có dấu cách, nhập lại chuỗi tại đây: ")
print(f"- Chuỗi ban đầu là: {chuoi}")
tam = list(chuoi)

# đẩy string vào list xong lật ngược qua reverse(), ép lại về string = hàm ''.join()

chuoi_lat_nguoc = ''.join(reversed(tam))
print(f"- Chuỗi sau khi lật ngược là: {chuoi_lat_nguoc}")
 
# sắp xếp string bằng sorted() của list, nếu là sắp xếp ngược thêm tham số reverse = True

chuoi_sap_xep_tang = ''.join(sorted(tam))
print(f"- Chuỗi sau khi sắp xếp tăng là: {chuoi_sap_xep_tang}")

# dùng kết quả phần trên

if chuoi == chuoi_lat_nguoc:
    print("- Chuỗi đối xứng!!!") 
else:
    print("- Chuỗi không đối xứng")

# ép set các kí tự của string --> dùng count tìm ra max --> gom vào list kí tự có count = max 
# Lưu ý, sử dụng count để đếm trên chuỗi, ko phải đếm trên set

out = []
max = 0
ki_tu = sorted(set(chuoi))
for ch in ki_tu:
    if chuoi.count(ch) > max:
        max = chuoi.count(ch)
for ch in ki_tu:
    if chuoi.count(ch) == max:
        out.append(ch)
print(f"- Kí tự có số lần xuất hiện nhiều nhất là: {' '.join(out)}, số lần xuất hiện là {max}")

# Chuyển thành hết chữ thường để check tập hợp

check = set(chuoi.lower())
quyuoc = {"a", "o", "i", "e", "u"}
if quyuoc.issubset(check) == True:
    print("- Chuỗi có đủ 5 nguyên âm")
else: 
    print("- Chuỗi ko đủ 5 nguyên âm")