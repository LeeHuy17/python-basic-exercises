# 6. Viết hàm cắt chuỗi họ tên thành chuỗi họ lót và chuỗi tên.

def cat_ho_ten(ho_ten):
    phan_tu = ho_ten.split()
    ho_lot = " ".join(phan_tu[:-1])  # Họ lót là tất cả phần tử trừ phần tử cuối cùng
    ten = phan_tu[-1]  # Tên là phần tử cuối cùng
    return ho_lot, ten

ho_lot, ten = cat_ho_ten("Nguyễn Văn A")
print(f"Họ lót: {ho_lot}, Tên: {ten}")  # Output: Họ lót: Nguyễn Văn, Tên: A