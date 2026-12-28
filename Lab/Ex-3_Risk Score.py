threat = int(input("Enter threat level (1-5): "))
vulnerability = int(input("Enter vulnerability level (1-5): "))
risk = threat * vulnerability
print("Risk Score:", risk)
if risk >= 15:
    print("High Risk")
elif risk >= 6:
    print("Medium Risk")
else:
    print("Low Risk")
