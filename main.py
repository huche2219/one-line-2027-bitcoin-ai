import os

LINE = "By 31 Dec 2027, at least three public companies will tell investors their AI agents settled real invoices in Bitcoin \u2014 no human clicked approve."

if __name__ == "__main__":
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)
