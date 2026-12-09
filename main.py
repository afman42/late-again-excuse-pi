import os

text = "My alarm worked perfectly; I just negotiated with it for forty minutes and lost."
assert 1 <= len(text) <= 139

output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(output_dir, exist_ok=True)
with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as entry_file:
    entry_file.write(text)
