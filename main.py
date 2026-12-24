"""Write the competition entry text to entry.txt in the output directory."""

import os

ENTRY = "[subject] in [place], [one clear action], [lighting], photorealistic, shallow depth of field, no text\nA red panda barista in a rainy Kyoto alley, pouring latte art, warm lantern light, photorealistic, shallow depth of field, no text"


def output_dir():
    # Prefer the mounted /output directory, fall back to a local output folder.
    if os.path.isdir("/output"):
        return "/output"
    return "output"


def main():
    directory = output_dir()
    os.makedirs(directory, exist_ok=True)
    with open(os.path.join(directory, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
