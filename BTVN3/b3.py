chuoi_a = input("- Nhập sở thích của người A: ")
chuoi_b = input("- Nhập sở thích của người B: ")

so_thich_a = set()
so_thich_b = set()

for so_thich in chuoi_a.split(","):
    so_thich = so_thich.strip().title()
    if so_thich != "":
        so_thich_a.add(so_thich)

for so_thich in chuoi_b.split(","):
    so_thich = so_thich.strip().title()
    if so_thich != "":
        so_thich_b.add(so_thich)

print(f"- Sở thích của người A: {so_thich_a}")
print(f"- Sở thích của người B: {so_thich_b}")

chung = so_thich_a & so_thich_b
chi_a = so_thich_a - so_thich_b
tat_ca = so_thich_a | so_thich_b

if len(chung) > 0:
    print(f"- Sở thích chung: {chung}")
else:
    print("- Hai người không có sở thích chung")

print(f"- Sở thích chỉ người A có: {chi_a}")
print(f"- Tất cả sở thích: {tat_ca}")

if len(tat_ca) == 0:
    ti_le = 0
else:
    ti_le = len(chung) / len(tat_ca) * 100

print(f"- Độ tương đồng: {ti_le:.2f}%")