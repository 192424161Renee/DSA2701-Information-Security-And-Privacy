import hashlib
original = "Approved course content"
modified = "Approved course contents"
h1 = hashlib.sha256(original.encode()).hexdigest()
h2 = hashlib.sha256(modified.encode()).hexdigest()
print("Original:", h1)
print("Modified:", h2)
print("Integrity:", "MATCH" if h1 == h2 else "CHANGED")
