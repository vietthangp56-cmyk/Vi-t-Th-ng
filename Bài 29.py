nam = int(input("Nhập số năm: "))
if nam%400==0 or (nam%4==0 and nam%100!=0):
    print("{0} là năm nhuận có 366 ngày".format(nam))
else:
    print("{0} là năm không nhuận có 365 ngày".format(nam))