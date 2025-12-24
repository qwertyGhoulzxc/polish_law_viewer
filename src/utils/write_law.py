import shutil
from pathlib import Path

from requests import Response

current_file = Path(__file__).resolve()
project_root = current_file.parent.parent.parent
save_dir = project_root / "cache"


def get_path(name: str):
    return save_dir / f"{Path(name).name}.pdf"


def write_law(res: Response, name: str) -> None:
    """
    Save the law response as a PDF file to the cache directory

    Args:
        res (Response): Response object containing binary PDF file
        name (str): File name

    Returns:
         None
    """
    try:
        file_path = get_path(name)
        save_dir.mkdir(exist_ok=True)
        with open(file_path, "wb") as f:
            for chunk in res.iter_content(chunk_size=8192):
                f.write(chunk)

    except OSError:
        print("Error with writing file to the system")


def delete_cache() -> None:
    try:
        if save_dir.is_dir() and save_dir.exists():
            shutil.rmtree(save_dir)
    except OSError:
        print("error with deleting cache")
