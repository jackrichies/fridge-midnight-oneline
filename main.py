import os, tempfile
ENTRY = "I opened the fridge at midnight for water and ate one forkful of our frozen anniversary cake top, earning my marriage its first performance review."
def main():
    assert 1 <= len(ENTRY) <= 280 and "\n" not in ENTRY and ENTRY.strip() == ENTRY, "entry must be one line within the gate"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    fd, staging = tempfile.mkstemp(dir=out_dir, prefix=".entry-", suffix=".tmp")
    with os.fdopen(fd, "w", encoding="utf-8", newline="") as handle:
        handle.write(ENTRY)
    os.chmod(staging, 0o644)
    os.replace(staging, os.path.join(out_dir, "entry.txt"))
if __name__ == "__main__":
    main()
