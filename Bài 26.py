#BÀI 26:
a=float(input("Nhập giá trị a: "))
b=float(input("Nhập giá trị b: "))
c=float(input("Nhập giá trị c: "))
d=float(input("Nhập giá trị d: "))
max=a
if b> max:
    max=b
if c>max:
    max=c
if d>max:
    max=d
print("{0} đạt giá trị lớn nhất trong 4 số".format(max))