assets = [
    ("Student database", "Weak administrator password", "Credential theft"),
    ("Web server", "Unpatched software", "Known software exploit"),
    ("Backup drive", "No physical lock", "Theft or loss")
]
for asset, weakness, threat in assets:
    print("Asset:", asset)
    print("Vulnerability:", weakness)
    print("Threat:", threat)
    print()
