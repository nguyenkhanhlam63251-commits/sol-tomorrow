import os
import pathlib

line = "SOL closes at $58.40 on December 11 after its twice-failed push above $62 drains the bids and sellers press it back toward $58.50 support."
pathlib.Path("/output").mkdir(parents=True, exist_ok=True)
pathlib.Path("/output/entry.txt").write_text(line, encoding="utf-8")
os.chmod("/output/entry.txt", 0o644)
