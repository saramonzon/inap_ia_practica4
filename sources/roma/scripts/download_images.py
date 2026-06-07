#!/usr/bin/env python3
"""Download destination images listed in images_manifest.json.

Usage:
    python scripts/download_images.py

The script downloads public Wikimedia Commons images into ./images using
semantic filenames such as coliseo_exterior.jpg.
"""

from __future__ import annotations

import json
import time
from pathlib import Path
from urllib.error import HTTPError, URLError
from urllib.request import Request, urlopen

ROOT = Path(__file__).resolve().parents[1]
MANIFEST = ROOT / "images_manifest.json"
OUTDIR = ROOT / "images"


def download(url: str, output: Path) -> None:
    request = Request(url, headers={"User-Agent": "travel-page-practice/1.0"})
    with urlopen(request, timeout=30) as response:
        output.write_bytes(response.read())


def main() -> int:
    OUTDIR.mkdir(exist_ok=True)
    items = json.loads(MANIFEST.read_text(encoding="utf-8"))
    failures = []

    for item in items:
        output = OUTDIR / item["filename"]
        if output.exists() and output.stat().st_size > 0:
            print(f"SKIP {item['filename']}")
            continue

        for attempt in range(3):
            try:
                download(item["source_url"], output)
                print(f"OK   {item['filename']}")
                time.sleep(1)
                break
            except HTTPError as exc:
                if exc.code == 429 and attempt < 2:
                    wait_seconds = 2 ** attempt
                    print(f"WAIT {item['filename']}: HTTP 429, retrying in {wait_seconds}s")
                    time.sleep(wait_seconds)
                    continue
                print(f"FAIL {item['filename']}: {exc}")
                failures.append(item)
                break
            except (URLError, TimeoutError, OSError) as exc:
                print(f"FAIL {item['filename']}: {exc}")
                failures.append(item)
                break

    if failures:
        print("\nSome images could not be downloaded automatically.")
        print("Open the corresponding credit_page/source_url manually and save them with the indicated filename.")
        return 1

    print("\nAll images downloaded.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
