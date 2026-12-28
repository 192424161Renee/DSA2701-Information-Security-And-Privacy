file = input("Enter file name: ")
suspicious = [".exe", ".bat", ".vbs", ".scr", ".js"]
if any(file.lower().endswith(ext) for ext in suspicious):
    print("Suspicious File Detected")
else:
    print("File Extension is Safe")
