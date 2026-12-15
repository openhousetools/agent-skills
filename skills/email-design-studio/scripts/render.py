"""Render an email HTML file to a full-height PNG at 600px wide, plus a 200px thumbnail
and 2x zoom crops (<out>-zoom-01.png ...) of ~450px slices for craft checks.
Usage: python3 render.py email.html out.png"""
import sys, pathlib
from playwright.sync_api import sync_playwright
_a = [a for a in sys.argv[1:] if not a.startswith('--')]
src, out = pathlib.Path(_a[0]).resolve(), _a[1]
with sync_playwright() as p:
    b = p.chromium.launch()
    pg = b.new_page(viewport={"width": 600, "height": 900})
    pg.goto(src.as_uri()); pg.wait_for_timeout(400)
    pg.screenshot(path=out, full_page=True)
    z = b.new_page(viewport={"width": 600, "height": 900}, device_scale_factor=2)
    z.goto(src.as_uri()); z.wait_for_timeout(400)
    zoom = out.rsplit('.', 1)[0] + '-zoom.png'; z.screenshot(path=zoom, full_page=True)
    b.close()
from PIL import Image
im = Image.open(out); t = im.resize((200, round(im.height * 200 / im.width)))
thumb = out.rsplit('.', 1)[0] + '-thumb.png'; t.save(thumb)
import glob, os
for old in glob.glob(out.rsplit('.', 1)[0] + '-zoom-[0-9]*.png'): os.remove(old)
zi = Image.open(zoom); n = 0
for y in range(0, zi.height, 900):
    n += 1; zi.crop((0, y, zi.width, min(y + 900, zi.height))).save(out.rsplit('.', 1)[0] + f'-zoom-{n:02d}.png')
import os; os.remove(zoom)
print(out, thumb, f'{n} zoom crops')
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from lint import lint
print('--- lint (fix every FAIL; check every WARN in the zoom crops) ---')
for lvl, msg in lint(str(src), 3 if '--newsletter' in sys.argv else 2): print(f'[{lvl}] {msg}')
