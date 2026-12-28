risk = input("Enter security risk: ").lower()
if risk == "virus":
    print("Recommended Control: Antivirus Software")
elif risk == "hacker":
    print("Recommended Control: Firewall")
elif risk == "weak password":
    print("Recommended Control: Strong Password and MFA")
elif risk == "data theft":
    print("Recommended Control: Encryption")
elif risk == "phishing":
    print("Recommended Control: Email Filtering and User Awareness")
else:
    print("Recommended Control: Security Monitoring")
