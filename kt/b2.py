def tinh(x, y) :
    x = int(input("Nhap gia san pham: "))
    y = int(input("Nhap so tien khach dua: "))
    z = y - x
    if z > 1000 :
        a = z//20000
        b = z%20000 // 10000
        c = z % 20000 % 10000 // 5000
        d = z % 20000 % 10000 % 5000 // 2000
        e = z % 20000 % 10000 % 5000 % 2000 // 1000
        return a, b, c, d, e
        print("So to : ", a + b + c + d + e)
    else :
        print("Khach dua thieu tien.")
tinh(42000, 100000)
print("So to : ", tinh(42000, 100000))