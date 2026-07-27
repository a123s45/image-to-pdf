# ConvertImagesToPdf.py
# Convert selected image files to a single PDF using img2pdf
# Called by SendTo shortcut with file paths as arguments

import sys
import os
import io
import traceback
from pathlib import Path
from datetime import datetime

import img2pdf
from PIL import Image

# ---------- Config ----------
LOG_FILE = r"C:\Users\Arcueid\AppData\Local\Scripts\convert_log.txt"
VALID_EXTS = {".jpg", ".jpeg", ".png", ".bmp", ".gif", ".tiff", ".tif", ".webp"}
NATIVE_EXTS = {".jpg", ".jpeg", ".png"}  # img2pdf native support

# ---------- Logging ----------
def log(msg):
    try:
        ts = datetime.now().strftime("%Y-%m-%d %H:%M:%S.%f")[:-3]
        with open(LOG_FILE, "a", encoding="utf-8") as f:
            f.write(f"[{ts}] {msg}\n")
    except Exception:
        pass  # Never let logging break the main flow

# ---------- Main ----------
def main():
    log("========== ConvertImagesToPdf.py started ==========")
    log(f"Python: {sys.version}")
    log(f"cwd: {os.getcwd()}")
    log(f"sys.argv: {sys.argv}")

    args = sys.argv[1:]
    log(f"args count: {len(args)}")

    if not args:
        log("ERROR: No files passed")
        return 1

    # ---------- Collect valid files ----------
    valid = []
    for f in args:
        if not f:
            continue
        f = f.strip().strip('"')
        if not f:
            continue
        if not os.path.isfile(f):
            log(f"Skip (not found): {f}")
            continue
        ext = os.path.splitext(f)[1].lower()
        if ext in VALID_EXTS:
            valid.append(os.path.abspath(f))
            log(f"Valid: {f}")
        else:
            log(f"Skip (ext {ext} not allowed): {f}")

    if not valid:
        log("ERROR: No valid image files after filtering")
        return 1

    log(f"Valid file count: {len(valid)}")

    # ---------- Determine output path ----------
    first = valid[0]
    dir_path = os.path.dirname(first)
    base = os.path.splitext(os.path.basename(first))[0]

    if len(valid) == 1:
        out_name = f"{base}.pdf"
    else:
        out_name = f"{base}_combined.pdf"

    out_path = os.path.join(dir_path, out_name)

    # Avoid overwriting
    n = 1
    while os.path.exists(out_path):
        if len(valid) == 1:
            out_name = f"{base}_{n}.pdf"
        else:
            out_name = f"{base}_combined_{n}.pdf"
        out_path = os.path.join(dir_path, out_name)
        n += 1

    log(f"Output path: {out_path}")

    # ---------- Convert to PDF ----------
    try:
        all_native = all(
            os.path.splitext(f)[1].lower() in NATIVE_EXTS
            for f in valid
        )

        if all_native:
            log("All native formats (jpg/png), using img2pdf directly")
            pdf_data = img2pdf.convert(valid)
        else:
            log("Some non-native formats, converting via Pillow to PNG bytes")
            images = []
            for f in valid:
                log(f"  Converting: {f}")
                with Image.open(f) as img:
                    # Convert palette/RGBA/LA to RGB for consistent output
                    if img.mode in ("RGBA", "LA", "P"):
                        img = img.convert("RGB")
                    buf = io.BytesIO()
                    img.save(buf, format="PNG")
                    images.append(buf.getvalue())
            pdf_data = img2pdf.convert(images)

        with open(out_path, "wb") as f:
            f.write(pdf_data)

        size = os.path.getsize(out_path)
        log(f"SUCCESS: Created {out_path} ({size} bytes)")
        log("========== Finished ==========")
        return 0

    except Exception as e:
        log(f"EXCEPTION: {type(e).__name__}: {e}")
        log(traceback.format_exc())
        log("========== Failed ==========")
        return 1

if __name__ == "__main__":
    sys.exit(main())
