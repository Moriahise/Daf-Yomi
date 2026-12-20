"""Korban HaEdah uses the Yerushalmi chapter tool with a separate store and credits."""
import sys
from functools import partial
from pathlib import Path

if __package__ in (None, ""):
    sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from lehrhaus import penei_moshe as tool

WORK = "korban-haedah"
COMMENTARY = tool.Commentary(WORK, "Korban HaEdah", "ChatGPT (OpenAI), AI-assisted translation",
                             "Beit Midrash translation (AI-assisted, ChatGPT)")
STORE = COMMENTARY.folder()
bundle = partial(tool.bundle, work=COMMENTARY)
prefill = partial(tool.prefill, work=COMMENTARY)
status = partial(tool.status, work=COMMENTARY)
comments = partial(tool.comments, work=COMMENTARY)
visible = partial(tool.visible, work=COMMENTARY)
apply = partial(tool.apply, work=COMMENTARY)
make = partial(tool.make, work=COMMENTARY)
check = partial(tool.check, work=COMMENTARY)
export = partial(tool.export, work=COMMENTARY)
downloads = partial(tool.downloads, work=COMMENTARY)

if __name__ == "__main__":
    sys.exit(tool.main(work=COMMENTARY))
