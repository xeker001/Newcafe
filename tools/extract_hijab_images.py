from __future__ import annotations

import json
import mimetypes
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
ZIP_PATH = ROOT / "AFIYA_25_Hijab_Images.zip"
OUTPUT_DIRS = (
    ROOT / "assets" / "hijabs",
    ROOT / "miniapp" / "public" / "images" / "hijabs",
)
IMAGE_EXTENSIONS = {".png", ".jpg", ".jpeg", ".webp"}


def png_signature(data: bytes) -> bool:
    return data.startswith(b"\x89PNG\r\n\x1a\n")


def jpeg_signature(data: bytes) -> bool:
    return data.startswith(b"\xff\xd8\xff")


def webp_signature(data: bytes) -> bool:
    return len(data) >= 12 and data.startswith(b"RIFF") and data[8:12] == b"WEBP"


def main() -> int:
    if not ZIP_PATH.is_file():
        raise FileNotFoundError(f"Uploaded archive not found: {ZIP_PATH}")

    for directory in OUTPUT_DIRS:
        directory.mkdir(parents=True, exist_ok=True)
        for old in directory.iterdir():
            if old.is_file() and old.name not in {".gitkeep", "manifest.json"}:
                old.unlink()

    extracted = []
    invalid = []

    with zipfile.ZipFile(ZIP_PATH, "r") as archive:
        candidates = sorted(
            (entry for entry in archive.infolist() if not entry.is_dir() and Path(entry.filename).suffix.lower() in IMAGE_EXTENSIONS),
            key=lambda entry: entry.filename,
        )

        for entry in candidates:
            original_name = Path(entry.filename).name
            if not original_name:
                continue

            data = archive.read(entry)
            if png_signature(data):
                image_format = "png"
            elif jpeg_signature(data):
                image_format = "jpeg"
            elif webp_signature(data):
                image_format = "webp"
            else:
                invalid.append({"file": original_name, "reason": "invalid image signature"})
                continue

            written_paths = set()
            for directory in OUTPUT_DIRS:
                destination = directory / original_name
                if destination in written_paths:
                    continue
                destination.write_bytes(data)
                written_paths.add(destination)

            extracted.append({
                "name": original_name,
                "path": f"/assets/hijabs/{original_name}",
                "publicPath": f"/images/hijabs/{original_name}",
                "format": image_format,
                "mime": mimetypes.guess_type(original_name)[0] or "application/octet-stream",
                "size": len(data),
            })

    manifest = {
        "archive": ZIP_PATH.name,
        "archivePath": "AFIYA_25_Hijab_Images.zip",
        "extractionDirectories": ["assets/hijabs", "miniapp/public/images/hijabs"],
        "count": len(extracted),
        "images": extracted,
        "invalid": invalid,
    }

    for directory in OUTPUT_DIRS:
        (directory / "manifest.json").write_text(
            json.dumps(manifest, ensure_ascii=False, indent=2), encoding="utf-8"
        )

    print(json.dumps({"archive": ZIP_PATH.name, "extracted": len(extracted), "invalid": len(invalid)}, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
