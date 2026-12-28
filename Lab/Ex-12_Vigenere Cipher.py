def vigenere(text, key, decrypt=False):
    result = ""
    j = 0
    for ch in text.upper():
        if ch.isalpha():
            shift = ord(key[j % len(key)].upper()) - 65
            if decrypt:
                shift = -shift
            result += chr((ord(ch) - 65 + shift) % 26 + 65)
            j += 1
        else:
            result += ch
    return result
cipher = vigenere("INFORMATION SECURITY", "KEY")
print("Ciphertext:", cipher)
print("Plaintext:", vigenere(cipher, "KEY", True))
