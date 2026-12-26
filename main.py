import os

ENTRY = "Third snooze at 6:47—your dream about the spreadsheet was my idea, and I needed eight more minutes of quiet. Blame the button, not me."

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
