from __future__ import annotations

import shutil
from pathlib import Path


ROOT_DIR = Path(__file__).resolve().parent
FRONTEND_DIR = ROOT_DIR / "frontend"
PUBLIC_DIR = ROOT_DIR / "public"


def _replace_tree(source: Path, destination: Path) -> None:
    if source.exists():
        shutil.copytree(source, destination, dirs_exist_ok=True)


def main() -> None:
    PUBLIC_DIR.mkdir(exist_ok=True)

    shutil.copy2(FRONTEND_DIR / "index.html", PUBLIC_DIR / "index.html")

    for directory_name in ("css", "js", "assets"):
        _replace_tree(FRONTEND_DIR / directory_name, PUBLIC_DIR / directory_name)

    dashboard_dir = PUBLIC_DIR / "dashboard"
    dashboard_dir.mkdir(exist_ok=True)
    shutil.copy2(FRONTEND_DIR / "pages" / "dashboard.html", dashboard_dir / "index.html")


if __name__ == "__main__":
    main()
