"""Write the one-line entry for the make.fun song-on-repeat bounty."""

import os

LINE = (
    "'Midnight City' by M83 has looped through four rainy seasons of "
    "late-night rides, and I still hit replay for its 3:40 saxophone "
    "solo, one notch too loud."
)


def main() -> None:
    assert 1 <= len(LINE) <= 200
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
