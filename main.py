import os

ENTRY_TEXT = "My alarm worked perfectly; I just negotiated with it for forty minutes and lost."


def write_entry():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as entry_file:
        entry_file.write(ENTRY_TEXT)


assert 1 <= len(ENTRY_TEXT) <= 139
write_entry()
