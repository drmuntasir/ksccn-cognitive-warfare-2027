#!/usr/bin/env python3
import os, re, subprocess, zipfile
from PIL import Image, ImageChops

HERE = os.path.dirname(os.path.abspath(__file__))
SRC_DIR = os.path.join(os.path.dirname(HERE), "interactive")
OUT_DIR = os.path.join(HERE, "generated")
RENDER_DIR = os.path.join(OUT_DIR, "rendered_orig")
os.makedirs(RENDER_DIR, exist_ok=True)
STEMS = ["01", "02", "03", "04", "05", "model_01_ooda_sensemaking", "model_02_doctrine_compass", "model_03_escalation_ladder"]

zip_path = os.path.join(OUT_DIR, "interactive_graphics.zip")
with zipfile.ZipFile(zip_path, "w", zipfile.ZIP_DEFLATED) as zf:
    for stem in STEMS:
        zf.write(os.path.join(SRC_DIR, stem + ".html"), arcname=f"graphics/{stem}.html")
print("Wrote", zip_path, os.path.getsize(zip_path), "bytes")

# For the interactive graphics: check if HTML already contains pre-rendered <svg>; if so, strip <script> before Chrome screenshot to prevent double-rendering!
for i in STEMS:
    html_path = os.path.join(SRC_DIR, f"{i}.html")
    raw_html = open(html_path, encoding="utf-8").read()
    has_svg = "<svg" in raw_html.lower()
    has_script = "<script" in raw_html.lower()
    render_src = html_path
    if has_svg and has_script:
        clean_html = re.sub(r"<script\b[^>]*>.*?</script>", "", raw_html, flags=re.S | re.I)
        render_src = os.path.join(OUT_DIR, f"{i}_noscript.html")
        open(render_src, "w", encoding="utf-8").write(clean_html)
        print(f"{i}.html: pre-rendered SVG + script detected -> rendering script-stripped copy")
    raw_png = os.path.join(RENDER_DIR, f"{i}_raw.png")
    out_png = os.path.join(RENDER_DIR, f"{i}_hires.png")
    cmd = [
        "google-chrome", "--headless=new", "--no-sandbox", "--disable-gpu",
        "--disable-dev-shm-usage", "--hide-scrollbars", "--force-device-scale-factor=2",
        "--window-size=760,2600", "--virtual-time-budget=6000",
        f"--screenshot={raw_png}", f"file://{render_src}",
    ]
    r = subprocess.run(cmd, capture_output=True, text=True, timeout=60)
    assert r.returncode == 0 and os.path.exists(raw_png), r.stderr[:300]
    im = Image.open(raw_png).convert("RGB")
    bg = Image.new("RGB", im.size, (255, 255, 255))
    bbox = ImageChops.difference(im, bg).getbbox()
    if bbox:
        pad = 24
        im = im.crop((max(0, bbox[0]-pad), max(0, bbox[1]-pad), min(im.width, bbox[2]+pad), min(im.height, bbox[3]+pad)))
    im.save(out_png, "PNG", optimize=True)
    print(f"{i}_hires.png: {im.size}, {os.path.getsize(out_png)} bytes")

