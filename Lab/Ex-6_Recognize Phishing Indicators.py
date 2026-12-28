message = input("Enter email message: ").lower()
words = ["urgent", "password", "verify", "click here", "prize", "bank"]
count = 0
for word in words:
    if word in message:
        count += 1
if count >= 2:
    print("Possible Phishing Email")
else:
    print("No Obvious Phishing Indicators")
