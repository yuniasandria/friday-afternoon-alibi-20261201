import os

LINE = "At 4:47 PM I archived the shared drive: 312 files named 'final_v2' matched my temp-file pattern. Restore runs Monday 9 AM; I've apologized to the logs."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
