"""Write the cat's one-line review to the judged output file.

The entry is written exactly as-is (no trailing newline added), so the
judged artifact matches the reviewed text byte for byte.
"""

import os

ENTRY = "He listed me as his emergency contact. I never answer the phone \\u2014 but I answer the tuna tin at 6 a.m., twice a day, and I have reviewed his life: the tin is the only appointment he never missed."

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)

if __name__ == "__main__":
    main()
