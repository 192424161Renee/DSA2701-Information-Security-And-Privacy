text = input("Enter a message: ").upper()
key = input("Enter key: ").upper()
result = ""
j = 0
for char in text:
    if char.isalpha():
        shift = ord(key[j % len(key)]) - 65
        result += chr((ord(char) - 65 + shift) % 26 + 65)
        j += 1
    else:
        result += char
print("Encrypted Message:", result)
