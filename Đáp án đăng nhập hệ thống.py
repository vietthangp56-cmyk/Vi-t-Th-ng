""" Ta có mật khẩu python123, hãy viết chương trình cho người dùng nhập một mật khẩu, nếu đúng thì in ra "Đăng nhập thành công", 
nếu sai thì in ra "Mật khẩu không đúng". Và khi đăng nhập thành công nhập tên, điểm của  người dùng và in ra kết quả cho người đó
 học sinh gì, nếu giỏi, khá hay trung bình.mức điểm giỏi là từ 8.0 trở lên, khá là từ 6.5 đến dưới 8.0, trung bình là dưới 6.5. """
password= "python123"
Người_dùng= input("Nhập mật khẩu để đăng nhập hệ thống: ")
if Người_dùng == password:
    print(" Đăng nhập thành công")
    name=str(input(" Nhập tên của bạn để biết kết quả học tập: "))
    Toán=float(input("Nhập điểm toán: "))
    Văn=float(input(" Nhập điểm văn: "))
    Anh=float(input("Nhập điểm anh: "))
    Điểm_trung_bình= (Toán + Văn + Anh) / 3
    if Điểm_trung_bình >= 8.0:
        print(f"{name} là học sinh giỏi với điểm trung bình là {Điểm_trung_bình:.2f}")
    elif Điểm_trung_bình >= 6.5:
        print(f"{name} là học sinh khá với điểm trung bình là {Điểm_trung_bình:.2f}")
    else:
        print(f"{name} là học sinh trung bình với điểm trung bình là {Điểm_trung_bình:.2f}")
else:
    print("Mật khẩu không đúng")
