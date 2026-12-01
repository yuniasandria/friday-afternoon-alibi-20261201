import os

PART_A = "At 4:47 PM I archived the shared drive: 312 files named 'final_v2' matched my temp-file pattern. "
PART_B = "Restore runs Monday 9 AM; I've apologized to the logs."

LINE = PART_A + PART_B

assert 1 <= len(LINE) <= 160 and LINE.strip(), "entry line must be 1-160 chars and not blank"


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
