#!/usr/bin/env python3
from pathlib import Path
import json
import urllib.request
import urllib.parse
import time

ROOT = Path(__file__).resolve().parents[1]
MANIFEST = ROOT / "images_manifest.json"
OUTDIR = ROOT / "images"
OUTDIR.mkdir(exist_ok=True)

def download(url: str, output_path: Path) -> None:
    req = urllib.request.Request(
        url,
        headers={
            "User-Agent": "travel-destination-web-practice/1.0"
        },
    )
    with urllib.request.urlopen(req, timeout=30) as response:
        output_path.write_bytes(response.read())

def main() -> None:
    images = json.loads(MANIFEST.read_text(encoding="utf-8"))
    for item in images:
        output_path = OUTDIR / item["filename"]
        if output_path.exists() and output_path.stat().st_size > 0:
            print(f"skip: {output_path.name}")
            continue

        url = item["source_url"]
        print(f"download: {item['title']} -> {output_path.name}")
        try:
            download(url, output_path)
            time.sleep(0.5)
        except Exception as exc:
            print(f"ERROR downloading {url}: {exc}")

if __name__ == "__main__":
    main()
