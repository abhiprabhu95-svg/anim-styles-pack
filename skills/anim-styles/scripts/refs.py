"""Anchor reference images for the style cards.

  python refs.py add <ID> <role> <image>   copy an image into refs/<ID>/<role>.jpg (resized, JPEG)
  python refs.py gallery                   rebuild refs/gallery.jpg, one gallery_<family>.jpg each and picker.html
  python refs.py picker                    rebuild refs/picker.html only (click-through style picker)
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


FAMILIES = {"A": "Cel and 2D", "B": "Built", "C": "Living media", "D": "3D and hybrid"}
SHOW = ("plate", "sheet", "texture")


def fit(im, w, h):
    """Whole image inside w x h on a dark ground. Nothing is cropped."""
    s = min(w / im.width, h / im.height)
    im = im.resize((max(1, round(im.width * s)), max(1, round(im.height * s))), Image.LANCZOS)
    tile = Image.new("RGB", (w, h), (24, 24, 26))
    tile.paste(im, ((w - im.width) // 2, (h - im.height) // 2))
    return tile


def picks(cid):
    roles = have(cid)
    out = [r for r in SHOW if r in roles]
    if "plate" not in roles and "frame" in roles:
        out.insert(0, "frame")
    return out


def contact(done, out, cols):
    tw, th, label_h, pad, gap = 400, 225, 46, 14, 4
    cell_w = 3 * tw + 2 * gap
    rows = -(-len(done) // cols)
    W = cols * (cell_w + pad) + pad
    H = rows * (th + label_h + pad) + pad
    sheet = Image.new("RGB", (W, H), (24, 24, 26))
    draw = ImageDraw.Draw(sheet)
    f = font(26)
    for i, (cid, name) in enumerate(done):
        x = pad + (i % cols) * (cell_w + pad)
        y = pad + (i // cols) * (th + label_h + pad)
        for j, r in enumerate(picks(cid)):
            sheet.paste(fit(Image.open(REFS / cid / f"{r}.jpg"), tw, th), (x + j * (tw + gap), y))
        draw.text((x + 2, y + th + 8), f"{cid}  {name}", fill=(240, 240, 240), font=f)
    sheet.save(out, "JPEG", quality=86, optimize=True)
    print(f"{out.relative_to(ROOT)}  {W}x{H}  {len(done)} cards")


def gallery():
    done = [(cid, name) for cid, name in cards() if have(cid)]
    if not done:
        sys.exit("no anchors yet")
    contact(done, REFS / "gallery.jpg", 2)
    for fam in FAMILIES:
        part = [c for c in done if c[0][0] == fam]
        if part:
            contact(part, REFS / f"gallery_{fam}.jpg", 2)
    picker()
    status()


def picker():
    """refs/picker.html: one self-contained page to browse, search and pick a style."""
    import base64, io, json
    meta = {}
    mf = REFS / "styles.json"
    if mf.exists():
        meta = {m["id"]: m for m in json.loads(mf.read_text(encoding="utf-8"))}
    data = []
    for cid, name in cards():
        if not have(cid):
            continue
        imgs = {}
        for r in picks(cid):
            buf = io.BytesIO()
            fit(Image.open(REFS / cid / f"{r}.jpg"), 640, 360).save(buf, "JPEG", quality=72, optimize=True)
            imgs[r] = base64.b64encode(buf.getvalue()).decode()
        m = meta.get(cid, {})
        data.append({"id": cid, "name": name, "about": m.get("about", ""), "tested": bool(m.get("tested")),
                     "fam": cid[0], "imgs": imgs})
    html = PICKER.replace("__FAMILIES__", json.dumps(FAMILIES)).replace("__DATA__", json.dumps(data))
    out = REFS / "picker.html"
    out.write_text(html, encoding="utf-8")
    print(f"{out.relative_to(ROOT)}  {out.stat().st_size / 1e6:.1f} MB  {len(data)} styles")


PICKER = """<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Anim Styles picker</title>
<style>
*{box-sizing:border-box}body{margin:0;background:#141416;color:#eee;font:15px/1.45 system-ui,Segoe UI,Arial,sans-serif}
header{position:sticky;top:0;z-index:5;background:#141416ee;backdrop-filter:blur(8px);padding:14px 18px;border-bottom:1px solid #2a2a2e}
h1{margin:0 0 10px;font-size:20px}
.bar{display:flex;gap:8px;flex-wrap:wrap;align-items:center}
input{flex:1;min-width:220px;padding:9px 12px;border-radius:8px;border:1px solid #3a3a40;background:#1d1d21;color:#eee;font-size:15px}
button{cursor:pointer;border:1px solid #3a3a40;background:#1d1d21;color:#ddd;padding:8px 13px;border-radius:8px;font-size:14px}
button.on{background:#eee;color:#111;border-color:#eee}
main{padding:18px;display:grid;gap:18px;grid-template-columns:repeat(auto-fill,minmax(420px,1fr))}
.card{background:#1b1b1f;border:1px solid #2a2a2e;border-radius:12px;overflow:hidden}
.card img{display:block;width:100%;aspect-ratio:16/9;object-fit:contain;background:#18181a;cursor:zoom-in}
.two{display:grid;grid-template-columns:1fr 1fr;gap:2px;margin-top:2px}
.info{padding:12px 14px 14px}.t{display:flex;gap:8px;align-items:baseline;flex-wrap:wrap}
.id{font-weight:700;color:#ffd84d}.n{font-weight:600;font-size:16px}.tag{font-size:12px;color:#8fd19e;border:1px solid #3d6b49;border-radius:20px;padding:1px 8px}
.a{color:#b9b9c0;margin:5px 0 10px}.cap{font-size:12px;color:#888;display:flex;justify-content:space-around;padding:4px 0 0}
#none{padding:40px;text-align:center;color:#888;display:none}
#box{position:fixed;inset:0;background:#000d;display:none;align-items:center;justify-content:center;z-index:9;cursor:zoom-out}
#box img{max-width:96vw;max-height:92vh}
#toast{position:fixed;bottom:22px;left:50%;transform:translateX(-50%);background:#eee;color:#111;padding:9px 16px;border-radius:8px;display:none;z-index:10}
</style></head><body>
<header><h1>Pick an animation style</h1>
<div class="bar"><input id="q" placeholder="Describe the look: clay, anime, watercolour, video game, puppets..." autofocus>
<span id="tabs"></span></div></header>
<main id="grid"></main><div id="none">Nothing matches. Try a simpler word.</div>
<div id="box"><img alt=""></div><div id="toast"></div>
<script>
const FAM=__FAMILIES__,DATA=__DATA__;let fam="";
const $=s=>document.querySelector(s),src=b=>"data:image/jpeg;base64,"+b;
const tabs=$("#tabs");[["","All"],...Object.entries(FAM)].forEach(([k,v])=>{const b=document.createElement("button");
b.textContent=v;b.onclick=()=>{fam=k;draw()};b.dataset.k=k;tabs.append(b," ")});
function draw(){const q=$("#q").value.toLowerCase().split(/\\s+/).filter(Boolean);
[...tabs.querySelectorAll("button")].forEach(b=>b.classList.toggle("on",b.dataset.k===fam));
const list=DATA.filter(d=>(!fam||d.fam===fam)&&q.every(w=>(d.id+" "+d.name+" "+d.about+" "+FAM[d.fam]).toLowerCase().includes(w)));
$("#none").style.display=list.length?"none":"block";
$("#grid").innerHTML=list.map(d=>{const i=d.imgs,first=i.plate||i.frame;return `<div class="card">
<img src="${src(first)}" alt="${d.name} location">
<div class="two">${i.sheet?`<img src="${src(i.sheet)}" alt="${d.name} character">`:""}${i.texture?`<img src="${src(i.texture)}" alt="${d.name} textures">`:""}</div>
<div class="info"><div class="t"><span class="id">${d.id}</span><span class="n">${d.name}</span>${d.tested?'<span class="tag">tested</span>':""}</div>
<div class="a">${d.about}</div><button data-id="${d.id}" data-name="${d.name}">Use this style</button></div></div>`}).join("")}
$("#q").oninput=draw;
$("#grid").onclick=e=>{const t=e.target;if(t.tagName==="IMG"){$("#box img").src=t.src;$("#box").style.display="flex"}
if(t.dataset.id){const text="/anim-styles "+t.dataset.id+" "+t.dataset.name+": ";
(navigator.clipboard?navigator.clipboard.writeText(text):Promise.reject()).catch(()=>{}).finally(()=>{
const o=$("#toast");o.textContent="Copied: "+text+" Paste it in chat and add your idea.";o.style.display="block";setTimeout(()=>o.style.display="none",3200)})}};
$("#box").onclick=()=>$("#box").style.display="none";draw();
</script></body></html>
"""


if __name__ == "__main__":
    cmd = sys.argv[1] if len(sys.argv) > 1 else "status"
    if cmd == "add" and len(sys.argv) == 5:
        add(*sys.argv[2:5])
    elif cmd == "gallery":
        gallery()
    elif cmd == "picker":
        picker()
    elif cmd == "status":
        status()
    else:
        sys.exit(__doc__)
