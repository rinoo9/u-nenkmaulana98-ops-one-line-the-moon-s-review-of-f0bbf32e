"""One Line: The Moon's Review of Earth.

Writes a single line, in the voice of the Moon reviewing Earth after
watching it for four billion years, to entry.txt in the output directory.
"""

import os


LINE = "Four billion years dragging your oceans around twice a day, and the best review I can give Earth is: great tides, terrible tenants."
# 131 characters: one line, in the Moon's voice, a review of Earth.


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
