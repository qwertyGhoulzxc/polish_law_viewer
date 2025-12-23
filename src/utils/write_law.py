from pathlib import Path

from requests import Response

current_file = Path(__file__).resolve()
project_root = current_file.parent.parent.parent
save_dir = project_root / "cache"
file_path = save_dir / "law.pdf"


def write_law(res: Response):
    try:
        save_dir.mkdir(exist_ok=True)
        with open(file_path, "wb") as f:
            for chunk in res.iter_content(chunk_size=8192):
                f.write(chunk)

    except OSError:
        print("Error with writing file to the system")
