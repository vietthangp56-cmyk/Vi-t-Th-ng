#Cách 1:
M= int(input("Nhập số nguyên M: " ))
N= int(input("Nhập số nguyên N: "))
if (M%2==0 and N%2==0) or (M%2!=0 and N%2!=0):
    print("Đúng")
else:
    print("Sai")
# Cách 2:
M= int(input("Nhập số nguyên M: " ))
N= int(input("Nhập số nguyên N: "))
if(M+N)%2==0:
    print("Đúng")
else:
    print("Sai")
