import os

LINE = "A TODO from 2019 in our codebase says 'fix before launch' — we've shipped twice since, and it now has more seniority than half the team."

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)

if __name__ == "__main__":
    main()
