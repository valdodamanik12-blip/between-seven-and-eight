import os

LINE = (
    "I stopped between 7 and 8 because the man from 8B mashed my Close Door "
    "button while making eye contact, so now we are both learning what waiting feels like."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
