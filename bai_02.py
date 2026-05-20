# 2. Viết chương trình đảo ngược thứ tự các từ có trong chuỗi.
#  Ví dụ: nhập "lap trinh bang ngon ngu python" → xuất: "python ngu ngon bang trinh lap"

def dao_nguoc_tu(chuoi):
    cac_tu = chuoi.split()
    cac_tu_dao_nguoc = cac_tu[::-1]
    return " ".join(cac_tu_dao_nguoc)

print(dao_nguoc_tu("lap trinh bang ngon ngu python"))  