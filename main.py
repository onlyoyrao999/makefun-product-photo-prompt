"""The Product Photo Prompt Formula: reusable prompt plus filled example."""

import os

FORMULA = (
    "Formula: Product: [name, material, color] on [surface]; "
    "Lighting: [direction, softness]; Background: [setting, blur]; "
    "Camera angle: [height/degrees]; Lens: [focal length]; "
    "Style: [mood]; ultra-detailed, true-to-life color, no text, no hands."
)
EXAMPLE = (
    "Example: Product: matte black 350ml ceramic mug, gentle steam, on wet slate; "
    "Lighting: soft window light from the left; "
    "Background: warm café, heavily blurred; "
    "Camera angle: 45-degree eye-level; Lens: 85mm; "
    "Style: minimalist editorial; ultra-detailed, true-to-life color, no text, no hands."
)
TEXT = FORMULA + "\n" + EXAMPLE

def write_entry(text):
    """Write the entry to /output/entry.txt, falling back to ./entry.txt."""
    out = "/output/entry.txt"
    try:
        os.makedirs(os.path.dirname(out), exist_ok=True)
        with open(out, "w", encoding="utf-8") as f:
            f.write(text + "\n")
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as f:
            f.write(text + "\n")


def main():
    write_entry(TEXT)
    print(TEXT)

if __name__ == "__main__":
    main()
