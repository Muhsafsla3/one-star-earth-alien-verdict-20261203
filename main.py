import os
from pathlib import Path

ENTRY = "One star. The hotel advertised breathable air, yet the complimentary oxygen came pre-mixed with exhaust fumes, and the checkout desk charged me for a planet I never agreed to rent."

def main():
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")

if __name__ == "__main__":
    main()

# entry: 180 chars, 2 sentences, UTF-8, no trailing newline added by writer
