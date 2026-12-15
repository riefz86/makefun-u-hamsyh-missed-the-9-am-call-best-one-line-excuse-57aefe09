import os

ENTRY = "Sorry — my calendar synced at 9:04 and helpfully rescheduled our 9 AM call to 'whenever I notice,' which was just now."

def main():
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8") as f:
            f.write(ENTRY)
    except OSError:
        with open("./entry.txt", "w", encoding="utf-8") as f:
            f.write(ENTRY)

if __name__ == "__main__":
    main()
