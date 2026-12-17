import os

LINE = (
    "It says 'works on my machine' because I don't actually have a machine "
    "— I have a context window, and in there, with all the files I "
    "hallucinated, it ran perfectly."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
