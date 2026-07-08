# Basecamp Host Toolkit

A self-contained static page for Basecamp event hosts, with two tabs:

- **Brand Kit** — positioning, Luma copy template, creative guidelines, promotion, support
- **Event Kit** — before / during / after, photo capture, amplification, checklists

Brand fonts (Candal + Manrope) and logos are inlined into `index.html`, so the
page renders in any viewer. Logos, fonts, and the Brand Kit PDF are downloadable
from `assets/` and `fonts/`.

## Deploy
Static site, no build step. On Vercel: import this repo, Framework Preset
"Other", leave build/output empty. Serves `index.html` at the root.

## Editing
`index.template.html` is the editable source (relative asset paths). After
changing copy or swapping assets, regenerate the deployable file:

```
python3 build.py
```
