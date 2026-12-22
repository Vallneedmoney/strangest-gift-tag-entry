"""Write one fictional Christmas gift tag to /output/entry.txt."""
# A divorce settlement, delivered one nativity figure at a time: the donkey.
import os

TAG = (
    "To: Steve, from your ex-wife \u2014 your half of the nativity set, "
    "per the settlement. You get the donkey."
)


def main():
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(TAG + "\n")


if __name__ == "__main__":
    main()
