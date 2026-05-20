# Bài 25:
a=float(input("Nhập giá trị a: "))
b=float(input("Nhập giá trị b: "))
c=float(input("Nhập giá trị c: "))
max = a
if b>max:
    max=b
if c>max:
    max=c
print("{0} là giá trị lớn nhất".format(max))