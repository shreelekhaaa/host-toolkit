"""
Build the deployable, self-contained host-kit/index.html.

Source of truth: index.template.html (clean, relative paths, easy to edit).
This script inlines the fonts and the DISPLAYED logos as base64 data URIs so
the page renders correctly in ANY viewer (even opened as a bare file), then
writes index.html. Download links and the Brand Kit PDF stay as real files in
fonts/ and assets/, which deploy alongside index.html on Vercel.

Run from the host-kit/ directory:  python3 build.py
"""
import base64, pathlib

html = pathlib.Path("index.template.html").read_text()

def b64(path):
    return base64.b64encode(pathlib.Path(path).read_bytes()).decode()

fonts = [
    "fonts/Candal-Regular.ttf",
    "fonts/Manrope-Regular.ttf",
    "fonts/Manrope-Medium.ttf",
    "fonts/Manrope-Bold.ttf",
]
logos = [
    "assets/basecamp-horizontal-black.png",
    "assets/basecamp-horizontal-white.png",
    "assets/basecamp-stacked-black.png",
    "assets/basecamp-stacked-white.png",
]

# Inline fonts in @font-face only:  url('fonts/X.ttf') -> url(data:...)
for path in fonts:
    needle = f"url('{path}')"
    assert needle in html, f"missing {needle}"
    html = html.replace(needle, f"url(data:font/ttf;base64,{b64(path)})")

# Inline DISPLAYED logos only:  src="assets/X.png" -> src="data:..."
# (download links use href="assets/X.png" and stay as real files)
for path in logos:
    html = html.replace(f'src="{path}"', f'src="data:image/png;base64,{b64(path)}"')

pathlib.Path("index.html").write_text(html)
print("Built index.html:", len(html) // 1024, "KB")
