import hashlib
file = input("Enter file name: ")
try:
    with open(file, "rb") as f:
        data = f.read()
    result = hashlib.sha256(data).hexdigest()
    print("File SHA-256 Hash:")
    print(result)
except FileNotFoundError:
    print("File Not Found")
