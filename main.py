import os

LINE = "My AI coworker cc'd the whole company at 3 a.m. to apologize for cc'ing the whole company again."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)
    print(len(LINE))


if __name__ == "__main__":
    main()
