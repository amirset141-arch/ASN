from pathlib import Path

# Tentukan folder target ('.' berarti folder tempat skrip ini dijalankan)
target_dir = Path(".")

# Ubah ke True jika ingin memproses file di dalam sub-folder sekaligus
RECURSIVE = False

items = target_dir.rglob("*") if RECURSIVE else target_dir.iterdir()

for item in items:
    # Hanya proses file (bukan folder) yang mengandung spasi
    if item.is_file() and " " in item.name:
        new_name = item.name.replace(" ", "_")
        new_path = item.with_name(new_name)

        # Hindari menimpa file yang sudah ada dengan nama target
        if not new_path.exists():
            item.rename(new_path)
            print(f"Renamed: '{item.name}' -> '{new_name}'")
        else:
            print(f"Skipped: '{new_name}' sudah ada.")