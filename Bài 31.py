giờ = int(input("Nhập giờ: "))
phút = int(input("Nhập phút: "))
giây = int(input("Nhập giây: "))
if giây + 1 ==60:
    phút+=1
    giây=0
if phút ==60:
    giờ+=1
    phút = 0
if giờ ==24
    giờ=1
print("{0} giờ {1} phút {2} giây".format(giờ,phút,giây))