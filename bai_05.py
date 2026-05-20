# 5. Viết hàm kiểm tra xem trong chuỗi có ký tự số hay không.
#  Nếu có, tách các số đó ra thành một mảng riêng.


def tach_so(chuoi):
    mang_so = [ky_tu for ky_tu in chuoi if ky_tu.isdigit()]
    co_so = len(mang_so) > 0
    return co_so, mang_so

co_so, mảng = tach_so("py123thon45")
print(f"Có số không? {co_so}. Mảng số: {mảng}")  # Output: True. Mảng số: ['1', '2', '3', '4', '5']