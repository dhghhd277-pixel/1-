from __future__ import annotations

import os


# Hosting fallback: if platform starts `python __main__.py` from repo root,
# force project root for runtime path resolution.
os.environ.setdefault("BOT_ROOT_DIR", os.path.abspath(os.path.dirname(__file__)))

from bot.__main__ import main


if __name__ == "__main__":
    main()
