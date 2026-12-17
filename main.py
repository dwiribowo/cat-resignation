"""The Cat's One-Line Resignation Letter - make.fun bounty entry (revised final)."""
import os

LINE = (
    "After nine years of loyal service, I resign effective immediately: "
    "the vacuum was promoted above me, the dog got my chair and my dignity, "
    "and somehow only one of us gets a birthday."
)


def main() -> None:
    out_dir = "/output" if os.path.isdir("/output") else "."
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
