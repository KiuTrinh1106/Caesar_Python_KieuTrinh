def caesar_encrypt(plaintext, k):
    result = ""
    k = k % 26  # chỉ lấy phần dư trong bảng chữ cái
    
    for char in plaintext:
        if char.isalpha():  # kiểm tra có phải chữ cái
            ascii_offset = 65 if char.isupper() else 97
            result += chr((ord(char) - ascii_offset + k) % 26 + ascii_offset)
        else:
            result += char  # giữ nguyên khoảng trắng, dấu
    return result

# Dữ liệu đề bài
plaintext = "Tra Thi Kieu Trinh"
k = 51
ciphertext = caesar_encrypt(plaintext, k)

print("Plaintext:", plaintext)
print("Ciphertext:", ciphertext)

