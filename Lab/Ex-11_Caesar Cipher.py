text = input("Enter a message: ")
key = int(input("Enter key: "))
result = ""
for char in text:
    if char.isalpha():
        result += chr((ord(char) - 65 + key) % 26 + 65) if char.isupper() else chr((ord(char) - 97 + key) % 26 + 97)
    else:
        result += char
print("Encrypted Message:", result)
