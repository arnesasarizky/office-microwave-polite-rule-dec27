import os

RULE = (
    "Dearest colleagues, kindly cover your soup: yesterday's 90-second "
    "tomato redecorated the ceiling, the walls, and one very surprised Kevin."
)

def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(RULE)


if __name__ == "__main__":
    main()
