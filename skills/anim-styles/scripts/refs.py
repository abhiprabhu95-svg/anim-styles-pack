"""Anchor reference images for the style cards.

  python refs.py add <ID> <role> <image>   copy an image into refs/<ID>/<role>.jpg (resized, JPEG)
  python refs.py gallery                   rebuild refs/gallery.jpg and print which cards have no anchors
  python refs.py status                    print the anchor table only

Roles: plate (empty environment in the medium), sheet (character turnaround in the medium),
sheet2 (second character), frame (a finished look frame: character inside the world).
texture (six close-up swatches of the medium's surfaces; attached to lock surface, line and grain).
Card IDs are read from the "## <ID> <name>" headings in styles/*.md.
"""
import re
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parent.parent
REFS = ROOT / "refs"
ROLES = ["plate", "sheet", "sheet2", "frame", "texture"]
LONG_SIDE = 2560
QUALITY = 88


def cards():
    out = []
    for f in sorted((ROOT / "styles").glob("*.md")):
        for line in f.read_text(encoding="utf-8").splitlines():
            m = re.match(r"^## ([A-D]\d+) (.+?)(?: \(.*)?$", line)
            if m:
                out.append((m.group(1), m.group(2).strip()))
    out.sort(key=lambda c: (c[0][0], int(c[0][1:])))
    return out


def add(card_id, role, src):
    if role not in ROLES:
        sys.exit(f"role must be one of {ROLES}")
    if card_id not in {c[0] for c in cards()}:
        sys.exit(f"{card_id} is not a card in styles/*.md")
    im = Image.open(src).convert("RGB")
    scale = LONG_SIDE / max(im.size)
    if scale < 1:
        im = im.resize((round(im.width * scale), round(im.height * scale)), Image.LANCZOS)
    dst = REFS / card_id / f"{role}.jpg"
    dst.parent.mkdir(parents=True, exist_ok=True)
    im.save(dst, "JPEG", quality=QUALITY, optimize=True)
    print(f"{dst.relative_to(ROOT)}  {im.width}x{im.height}  {dst.stat().st_size // 1024} KB")


def have(card_id):
    return [r for r in ROLES if (REFS / card_id / f"{r}.jpg").exists()]


def status():
    missing = []
    for cid, name in cards():
        roles = have(cid)
        print(f"{cid:4} {name:38} {', '.join(roles) if roles else '-'}")
        if len(roles) < 2:
            missing.append(cid)
    print(f"\n{len(cards()) - len(missing)} of {len(cards())} cards have anchors (two images or more).")
    if missing:
        print("Still need anchors:", " ".join(missing))


def font(size):
    for name in ("arialbd.ttf", "DejaVuSans-Bold.ttf", "Arial Bold.ttf"):
        try:
            return ImageFont.truetype(name, size)
        except OSError:
            pass
    return ImageFont.load_default()


def gallery():
    cell_w, cell_h, label_h, pad, cols = 960, 360, 44, 12, 3
    done = [(cid, name) for cid, name in cards() if have(cid)]
    if not done:
        sys.exit("no anchors yet")
    rows = -(-len(done) // cols)
    W = cols * (cell_w + pad) + pad
    H = rows * (cell_h + label_h + pad) + pad
    sheet = Image.new("RGB", (W, H), (24, 24, 26))
    draw = ImageDraw.Draw(sheet)
    f = font(24)
    for i, (cid, name) in enumerate(done):
        x = pad + (i % cols) * (cell_w + pad)
        y = pad + (i // cols) * (cell_h + label_h + pad)
        roles = have(cid)
        # left to right: plate (or frame), sheet, texture, whichever exist
        picks = [r for r in ("plate", "frame") if r in roles][:1] + [r for r in ("sheet", "texture") if r in roles]
        w_each = cell_w // len(picks)
        for j, r in enumerate(picks):
            im = Image.open(REFS / cid / f"{r}.jpg")
            s = max(w_each / im.width, cell_h / im.height)
            im = im.resize((round(im.width * s) + 1, round(im.height * s) + 1), Image.LANCZOS)
            left = (im.width - w_each) // 2
            top = (im.height - cell_h) // 2
            sheet.paste(im.crop((left, top, left + w_each, top + cell_h)), (x + j * w_each, y))
        draw.text((x + 4, y + cell_h + 8), f"{cid}  {name}", fill=(240, 240, 240), font=f)
    out = REFS / "gallery.jpg"
    sheet.save(out, "JPEG", quality=85, optimize=True)
    print(f"{out.relative_to(ROOT)}  {W}x{H}  {len(done)} cards")
    status()


if __name__ == "__main__":
    cmd = sys.argv[1] if len(sys.argv) > 1 else "status"
    if cmd == "add" and len(sys.argv) == 5:
        add(*sys.argv[2:5])
    elif cmd == "gallery":
        gallery()
    elif cmd == "status":
        status()
    else:
        sys.exit(__doc__)
