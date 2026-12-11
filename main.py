import os

TEXT = "By Dec 2027, AI agents will hold their own Bitcoin wallets and pay each other for compute, but most humans will still cash out to dollars for rent."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(TEXT)
