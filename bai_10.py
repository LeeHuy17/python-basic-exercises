# 10. Viết chương trình nhập vào một số có 3 chữ số, xuất ra dòng chữ mô tả giá trị con số đó.
#  Ví dụ: nhập 123 → xuất: "một trăm hai mươi ba"

def doc_so_ba_chu_so(so):
    if 100 <= so <= 999:
        chu_so = ["không", "một", "hai", "ba", "bốn", "năm", "sáu", "bảy", "tám", "chín"]
        tram = so // 100
        chuc = (so % 100) // 10
        don_vi = so % 10
        
        ket_qua = f"{chu_so[tram]} trăm"
        
        if chuc > 0:
            ket_qua += f" {chu_so[chuc]} mươi"
        
        if don_vi > 0:
            ket_qua += f" {chu_so[don_vi]}"
        
        return ket_qua.strip()
    else:
        return "Vui lòng nhập một số có 3 chữ số."

print(doc_so_ba_chu_so(128))  # Output: "một trăm hai mươi tám"