from collections import Counter
def chuan_hoa(s):
    return " ".join(word.capitalize() for word in s.strip().split())

input1 = input()
input2 = input()
ds = [chuan_hoa(x) for x in input1.split(",")]

print("Danh sách sản phẩm:")
print(ds)
print("Tổng số sản phẩm:", len(ds))

if len(ds) % 2 == 1:
    print("Sản phẩm ở giữa:", ds[len(ds) // 2])

dem = Counter(ds)
max_lan = max(dem.values())

sp_max = sorted([sp for sp, sl in dem.items() if sl == max_lan])

print(f"Sản phẩm mua nhiều nhất ({max_lan} lần):")
for sp in sp_max:
    print(sp)

input2 = chuan_hoa(input2)
so_lan = dem.get(input2, 0)

if so_lan > 0:
    print(f"{input2} xuất hiện {so_lan} lần.")
else:
    print(f"{input2} không có trong danh sách.")

ds.insert(0, "Bánh Nabati")

if "Sữa" in ds:
    ds.remove("Sữa")

print("Danh sách sau khi cập nhật:")
print(ds)