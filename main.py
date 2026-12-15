"""friday-deploy-pain: writes the entry line to entry.txt and echoes it."""

import os

LINE = (
    'Deploying on Friday is just scheduling your incident for the weekend, '
    'when the on-call is you and every bar is closed.'
)


def main() -> None:
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
