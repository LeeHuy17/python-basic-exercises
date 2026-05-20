# 1. Viết chương trình đổi các từ ở đầu câu sang chữ hoa và những từ không phải đầu câu sang chữ thường.
#  Ví dụ: nGuYen vAN a → Nguyen Van A

def chuan_hoa_ten(chuoi):
    return chuoi.title()

print(chuan_hoa_ten("nGuYen vAN a"))  # Output: Nguyen Van A