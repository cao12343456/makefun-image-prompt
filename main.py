import os

ENTRY = '[subject] in [place], [one clear action], [lighting], photorealistic, shallow depth of field, no text\nA red panda barista in a rainy Kyoto alley, pouring latte art, warm lantern light, photorealistic, shallow depth of field, no text'


def main():
    out = "/output"
    try:
        os.makedirs(out, exist_ok=True)
    except OSError:
        out = "output"
        os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
