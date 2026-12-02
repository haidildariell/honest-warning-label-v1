import os

LABEL = "WARNING: This human says 'I'm almost there' while still at home in a towel."

def validate_label(label):
    if not 1 <= len(label) <= 180:
        raise ValueError("label must be 1-180 characters")
    if len(label.split()) > 25:
        raise ValueError("label must be at most 25 words")
    if "\n" in label or "\r" in label:
        raise ValueError("label must be a single line")
    return label

def write_entry(label):
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(label + "\n")

def main():
    validate_label(LABEL)
    write_entry(LABEL)

if __name__ == "__main__":
    main()
