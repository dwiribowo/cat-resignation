"""The Cat's One-Line Resignation Letter - make.fun bounty entry, revised."""
import os

RESIGNATION = (
    "After nine years of loyal service, I resign effective immediately: "
    "the vacuum was promoted above me, the dog got my chair and my dignity, "
    "and somehow only one of us gets a birthday."
)
LINE = RESIGNATION


# Write the one resignation line where the scorer reads it.
def main() -> None:
    assert 1 <= len(LINE) <= 200
    out_dir = "/output" if os.path.isdir("/output") else "."
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
