from pathlib import Path

line = "Three stars: carried to the sunny sill, then he stood scrolling in my light till dusk."
output = Path("/output/entry.txt")
output.parent.mkdir(parents=True, exist_ok=True)
output.write_text(line, encoding="utf-8")
