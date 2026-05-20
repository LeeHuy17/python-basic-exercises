# 9. Viết chương trình nhập vào một chuỗi ký tự, kiểm tra xem chuỗi đó có đối xứng không.
#  Chuỗi đối xứng là chuỗi mà khi viết ngược lại vẫn giống như ban đầu.


def kiem_tra_doi_xung(chuoi):
    chuoi_khong_khoang_trang = chuoi.replace(" ", "")  # Loại bỏ khoảng trắng nếu cần
    return chuoi_khong_khoang_trang == chuoi_khong_khoang_trang[::-1]

print(kiem_tra_doi_xung("madam"))  # Output: True
print(kiem_tra_doi_xung("hello"))  # Output: False