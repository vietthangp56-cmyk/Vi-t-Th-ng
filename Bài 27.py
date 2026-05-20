a=float(input("Nhập giá trị a: "))
b=float(input("Nhập giá trị b: "))
c=float(input("Nhập giá trị c: "))
d=float(input("Nhập giá trị d: "))
e=float(input("Nhập giá trị e: "))
min = a
if b<min:
    min=b
if c<min:
    min=c
if d<min:
    min=d
if e<min:
    min=e
print("{0} là giá trị nhỏ nhất trong 5 số".format(min))