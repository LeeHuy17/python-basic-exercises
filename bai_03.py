# 3. Viết chương trình tìm kiếm ký tự xuất hiện nhiều nhất trong chuỗi.

def ky_tu_xuat_hien_nhieu_nhat(chuoi):
    if not chuoi:
        return None
    chuoi_khong_khoang_trang = chuoi.replace(" ", "")
    return max(chuoi_khong_khoang_trang, key=chuoi_khong_khoang_trang.count)

print(ky_tu_xuat_hien_nhieu_nhat("hello world"))  