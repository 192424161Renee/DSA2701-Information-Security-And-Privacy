score = 0
questions = [
    ("What is a strong password?", "A"),
    ("What does CIA stand for?", "B"),
    ("Should you click unknown links?", "C")
]
options = [
    ["A. Mix of letters, numbers and symbols", "B. 12345", "C. Name"],
    ["A. Computer Internet Access", "B. Confidentiality Integrity Availability", "C. Cyber Information Access"],
    ["A. Yes", "B. Always", "C. No"]
]
for i in range(3):
    print("\n", questions[i][0])
    for option in options[i]:
        print(option)
    answer = input("Enter answer: ").upper()
    if answer == questions[i][1]:
        print("Correct")
        score += 1
    else:
        print("Wrong")
print("Final Score:", score, "/ 3")
