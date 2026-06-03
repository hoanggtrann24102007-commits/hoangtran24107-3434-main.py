# def tinh_bmi(can_nang, chieu_cao):
#     bmi = can_nang / (chieu_cao ** 2)
#     return bmi


# print("BMI 1:", round(tinh_bmi(60, 1.65), 2))
# print("BMI 2:", round(tinh_bmi(70, 1.75), 2))
# print("BMI 3:", round(tinh_bmi(50, 1.60), 2))










def phan_loai_hoc_luc(*diem_so):
    diem_tb = sum(diem_so) / len(diem_so)

    if diem_tb >= 9:
        xep_loai = "Xuất sắc"
    elif diem_tb >= 8:
        xep_loai = "Giỏi"
    elif diem_tb >= 6.5:
        xep_loai = "Khá"
    elif diem_tb >= 5:
        xep_loai = "Trung bình"
    else:
        xep_loai = "Yếu"


