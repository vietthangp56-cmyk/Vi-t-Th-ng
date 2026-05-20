giay = int(input("Nhập vào số giây: "))
gio = (giay//3600)
giay %=3600
phut = int(giay//60)
giay %=60
print("{0} giờ {1} phút {2} giây".format(gio,phut,giay))
