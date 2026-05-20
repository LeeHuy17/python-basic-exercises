# 8. Viết chương trình đổi chữ xen kẽ: một chữ hoa và một chữ thường.
#  Ví dụ: nhập "ABCDEfgh" → xuất: "AbCdEfGh"

def doi_chu_xen_ke(chuoi):
    ket_qua = ""
    for i, ky_tu in enumerate(chuoi):
        if i % 2 == 0:
            ket_qua += ky_tu.upper()  # Chữ hoa cho vị trí chẵn
        else:
            ket_qua += ky_tu.lower()  # Chữ thường cho vị trí lẻ
    return ket_qua

print(doi_chu_xen_ke("ABCDEfgh"))  # Output: AbCdEfGh