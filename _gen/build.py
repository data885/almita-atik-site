#!/usr/bin/env python3
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from content_a import COMPANY, pages_a
from content_b import pages_b
from engine import LANGS, check, file_for, path, render, self_test, write_support


def main() -> None:
    self_test()
    pages = pages_a() + pages_b()
    keys = [page["key"] for page in pages]
    if len(keys) != len(set(keys)):
        raise SystemExit(f"duplicate keys: {keys}")
    for page in pages:
        page["_company"] = COMPANY
        for lang in LANGS:
            target = file_for(path(lang, page["key"]))
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_text(render(page, lang), encoding="utf-8")
    write_support()
    check(pages)
    print("ok", len(pages), "pages x", len(LANGS))


if __name__ == "__main__":
    main()
