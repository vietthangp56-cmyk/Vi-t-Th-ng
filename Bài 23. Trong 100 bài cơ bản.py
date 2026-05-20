a= int(input("Nhập số nguyên dương a:" ))
b= int(input("Nhập số nguyên dương b:" ))
if a%b==0:
    print("{0} là ước của {1}".format(b,a))
else:
    print("{0} không phải là ước của {1}".format(b,a))
if b%a==0:
    print("{0} là ước của {1}".format(a,b))
else:
    print("{0} không phải là ước của {1}".format(a,b))
       