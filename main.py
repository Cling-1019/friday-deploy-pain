import os

WORDS = [
    "Deploying", "on", "Friday", "is", "just", "scheduling",
    "your", "weekend", "to", "be", "paged", "by", "past-you,",
    "who", "had", "confidence,", "zero", "tests,", "and", "no", "rollback.",
]


def entry_text():
    return " ".join(WORDS)


if __name__ == "__main__":
    text = entry_text()
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(folder, exist_ok=True)
    with open(os.path.join(folder, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(text)
    print(text)
