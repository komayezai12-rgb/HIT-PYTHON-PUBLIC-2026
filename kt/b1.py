def da_thuc(x, a):
    s = 0
    n = len(a)

    for i in range(n):
        s = s + a[i] * x ** (n - 1 - i)

    return s

# Nhập dữ liệu
x = int(input("Nhập x: "))
a = list(map(int, input("Nhập các hệ số: ").split()))

print(da_thuc(x, a))


    

   