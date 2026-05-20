# 4. Viết chương trình nhập một chuỗi bất kỳ, liệt kê số lần xuất hiện của mỗi ký tự.

def dem_ky_tu(chuoi):
    ket_qua = {}
    for ky_tu in chuoi:
        if ky_tu != " ":  # Bỏ qua khoảng trắng nếu cần
            ket_qua[ky_tu] = ket_qua.get(ky_tu, 0) + 1
    return ket_qua

print(dem_ky_tu("apple")) 