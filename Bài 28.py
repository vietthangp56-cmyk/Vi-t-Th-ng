so_thu_1= int(input("Nhập số thứ 1: ")) 
so_thu_2= int(input("Nhập số thứ 2: "))
Nhap_phep_toan=str(input("Nhập phép toán: "))
if Nhap_phep_toan=="+":
    print("{0} + {1} = ".format(so_thu_1,so_thu_2), so_thu_1 + so_thu_2)
if Nhap_phep_toan=="-":
     print("{0} - {1} = ".format(so_thu_1,so_thu_2), so_thu_1 - so_thu_2)
if Nhap_phep_toan=="*":
     print("{0} * {1} = ".format(so_thu_1,so_thu_2), so_thu_1 * so_thu_2)
if Nhap_phep_toan=="/":
     print("{0} / {1} = ".format(so_thu_1,so_thu_2), so_thu_1 / so_thu_2)
if Nhap_phep_toan=="//":
     print("{0} // {1} = ".format(so_thu_1,so_thu_2), so_thu_1 // so_thu_2)
if Nhap_phep_toan=="%":
     print("{0} % {1} = ".format(so_thu_1,so_thu_2), so_thu_1 % so_thu_2)
if Nhap_phep_toan=="**":
     print("{0} ** {1} = ".format(so_thu_1,so_thu_2), so_thu_1 ** so_thu_2)