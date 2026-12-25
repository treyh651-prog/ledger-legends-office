"""Render Ledger Legends placeholder art from art/sprites.json.

Outputs (under art/):
  sprites/<id>.png      native size (16x16 temps, 20x20 bosses)
  sprites/<id>@4x.png   4x nearest-neighbor
  cast-contact-sheet.png
  tileset.png + tileset.json   16 px placeholder office tiles
  scale-test.png        temps and bosses against a desk and wall at 4x

Usage: python3 tools/render_art.py <repo root>
"""
import json
import sys
from pathlib import Path

from PIL import Image, ImageDraw

ROOT = Path(sys.argv[1] if len(sys.argv) > 1 else ".")
ART = ROOT / "art"
TILE = 16
SCALE = 4

C = {
    "wall": "#1B2A4A", "wall_dk": "#14213D", "gold": "#D4A84B", "gold_lt": "#F0CF7E",
    "desk_top": "#C8995A", "desk_front": "#A67C3D", "desk_edge": "#8A6430",
    "chair": "#6E4E26", "chair_lt": "#8A6430",
    "wood": "#C9B28A", "wood_ln": "#BEA67C", "tile": "#D8D2C4", "tile_ln": "#C4BDAF",
    "crash": "#E3B9B4", "crash_ln": "#D9A7A1",
    "leaf": "#3F7D3A", "leaf_lt": "#4F8F4A", "leaf_dk": "#2F6A33", "pot": "#C8693B", "pot_dk": "#A8542C",
    "screen": "#2A9D8F", "screen_lt": "#5FC9BB", "ink": "#16121F", "steel": "#9AA3AD", "steel_dk": "#7A8290",
    "cream": "#F3EAD2", "vault": "#8A7A5A", "ok": "#6CC04A",
}


def hexrgba(h):
    h = h.lstrip("#")
    return (int(h[0:2], 16), int(h[2:4], 16), int(h[4:6], 16), 255)


def sprite_image(s):
    n = s["size"]
    img = Image.new("RGBA", (n, n), (0, 0, 0, 0))
    px = img.load()
    for y, row in enumerate(s["rows"]):
        for x, ch in enumerate(row):
            if ch != ".":
                px[x, y] = hexrgba(s["palette"][ch])
    return img


def up(img, k=SCALE):
    return img.resize((img.width * k, img.height * k), Image.NEAREST)


# ---------- tiles ----------
def new(w=TILE, h=TILE, fill=None):
    return Image.new("RGBA", (w, h), hexrgba(fill) if fill else (0, 0, 0, 0))


def t_wall():
    im = new(fill=C["wall"]); d = ImageDraw.Draw(im)
    d.line([(0, 7), (15, 7)], fill=C["wall_dk"]); d.line([(0, 15), (15, 15)], fill=C["wall_dk"])
    d.line([(4, 0), (4, 6)], fill=C["wall_dk"]); d.line([(12, 8), (12, 14)], fill=C["wall_dk"])
    return im


def t_wall_trim():
    im = t_wall(); d = ImageDraw.Draw(im)
    d.rectangle([0, 13, 15, 14], fill=C["gold"]); d.line([(0, 13), (15, 13)], fill=C["gold_lt"])
    d.line([(0, 15), (15, 15)], fill=C["ink"])
    return im


def t_floor(base, line):
    im = new(fill=base); d = ImageDraw.Draw(im)
    d.line([(0, 7), (15, 7)], fill=line); d.line([(0, 15), (15, 15)], fill=line)
    d.line([(9, 0), (9, 6)], fill=line); d.line([(3, 8), (3, 14)], fill=line)
    return im


def t_tile():
    im = new(fill=C["tile"]); d = ImageDraw.Draw(im)
    d.line([(0, 15), (15, 15)], fill=C["tile_ln"]); d.line([(15, 0), (15, 15)], fill=C["tile_ln"])
    return im


def t_chair():
    im = new(); d = ImageDraw.Draw(im)
    d.rectangle([3, 2, 12, 9], fill=C["chair"], outline=C["ink"])
    d.line([(4, 3), (11, 3)], fill=C["chair_lt"])
    d.rectangle([2, 9, 13, 12], fill=C["chair_lt"], outline=C["ink"])
    d.line([(4, 13), (4, 15)], fill=C["ink"]); d.line([(11, 13), (11, 15)], fill=C["ink"])
    return im


def t_plant():
    im = new(); d = ImageDraw.Draw(im)
    d.ellipse([2, 0, 13, 9], fill=C["leaf"], outline=C["leaf_dk"])
    d.point([(5, 3), (8, 2), (10, 5), (6, 6)], fill=C["leaf_lt"])
    d.rectangle([4, 9, 11, 15], fill=C["pot"], outline=C["ink"])
    d.line([(5, 10), (10, 10)], fill=C["pot_dk"])
    return im


def t_monitor():
    im = new(); d = ImageDraw.Draw(im)
    d.rectangle([1, 2, 14, 11], fill=C["ink"])
    d.rectangle([2, 3, 13, 10], fill=C["screen"])
    d.line([(3, 4), (8, 4)], fill=C["screen_lt"]); d.line([(3, 6), (10, 6)], fill=C["screen_lt"])
    d.rectangle([6, 12, 9, 13], fill=C["ink"]); d.rectangle([4, 14, 11, 15], fill=C["ink"])
    return im


def t_desk():
    im = new(32, 32); d = ImageDraw.Draw(im)
    d.rectangle([0, 8, 31, 19], fill=C["desk_top"], outline=C["ink"])
    d.line([(1, 9), (30, 9)], fill=C["gold_lt"])
    d.rectangle([0, 19, 31, 31], fill=C["desk_front"], outline=C["ink"])
    d.line([(2, 20), (2, 30)], fill=C["desk_edge"]); d.line([(29, 20), (29, 30)], fill=C["desk_edge"])
    d.rectangle([12, 24, 19, 25], fill=C["desk_edge"])
    return im


def t_boss_desk():
    im = t_desk(); d = ImageDraw.Draw(im)
    d.rectangle([0, 8, 31, 19], outline=C["gold"])
    d.rectangle([0, 19, 31, 31], outline=C["gold"])
    d.rectangle([12, 24, 19, 25], fill=C["gold"])
    return im


def t_vault():
    im = new(32, 32); d = ImageDraw.Draw(im)
    d.ellipse([1, 1, 30, 30], fill=C["vault"], outline=C["gold"], width=3)
    d.ellipse([12, 12, 19, 19], fill=C["ok"], outline=C["ink"])
    for a, b in [((15, 4), (16, 9)), ((15, 22), (16, 27)), ((4, 15), (9, 16)), ((22, 15), (27, 16))]:
        d.rectangle([a, b], fill=C["gold"])
    return im


def t_coffee():
    im = new(16, 32); d = ImageDraw.Draw(im)
    d.rectangle([1, 2, 14, 31], fill="#2B2236", outline=C["ink"])
    d.ellipse([6, 5, 9, 8], fill="#F6D65A")
    d.rectangle([4, 18, 11, 25], fill=C["cream"], outline=C["ink"])
    d.line([(1, 29), (14, 29)], fill=C["steel_dk"])
    return im


TILES = [
    ("wall", t_wall), ("wall-trim", t_wall_trim),
    ("floor-wood", lambda: t_floor(C["wood"], C["wood_ln"])), ("floor-breakroom", t_tile),
    ("floor-crashout", lambda: t_floor(C["crash"], C["crash_ln"])),
    ("chair", t_chair), ("plant", t_plant), ("monitor", t_monitor),
    ("desk", t_desk), ("boss-desk", t_boss_desk), ("vault-door", t_vault), ("coffee-machine", t_coffee),
]


def build_tileset():
    imgs = [(name, fn()) for name, fn in TILES]
    cols, cell = 8, 32
    rows = (len(imgs) + cols - 1) // cols
    sheet = Image.new("RGBA", (cols * cell, rows * cell), (0, 0, 0, 0))
    meta = {"tileSize": TILE, "cell": cell, "tiles": []}
    for i, (name, im) in enumerate(imgs):
        x, y = (i % cols) * cell, (i // cols) * cell
        sheet.paste(im, (x, y), im)
        meta["tiles"].append({"name": name, "x": x, "y": y, "w": im.width, "h": im.height})
    sheet.save(ART / "tileset.png")
    up(sheet).save(ART / "tileset@4x.png")
    (ART / "tileset.json").write_text(json.dumps(meta, indent=2))
    return dict(imgs)


def build_scale_test(tiles, sprites):
    by = {s["id"]: sprite_image(s) for s in sprites}
    W, H = 12 * TILE, 7 * TILE
    sc = Image.new("RGBA", (W, H), hexrgba("#0F1A33"))
    for tx in range(12):
        sc.paste(tiles["wall"], (tx * TILE, 0))
        sc.paste(tiles["wall"], (tx * TILE, TILE))
        sc.paste(tiles["wall-trim"], (tx * TILE, 2 * TILE))
        for ty in range(3, 7):
            sc.paste(tiles["floor-wood"], (tx * TILE, ty * TILE))
    sc.paste(tiles["plant"], (4, 3 * TILE + 2), tiles["plant"])
    # temp at a desk: sprite sits behind the desk, desk drawn on top
    for sid, dx in (("glorp", 20), ("pip", 60)):
        spr = by[sid]
        sc.paste(spr, (dx + 15, 3 * TILE + 2), spr)
        sc.paste(tiles["desk"], (dx, 3 * TILE + 4), tiles["desk"])
        sc.paste(tiles["monitor"], (dx + 1, 3 * TILE + 1), tiles["monitor"])
    # a temp standing on the floor
    sc.paste(by["doug"], (100, 5 * TILE - 4), by["doug"])
    # boss at a boss desk and a boss standing
    sc.paste(by["the-fallen"], (128, 3 * TILE - 4), by["the-fallen"])
    sc.paste(tiles["boss-desk"], (128, 3 * TILE + 4), tiles["boss-desk"])
    sc.paste(by["the-leviathan"], (164, 5 * TILE - 8), by["the-leviathan"])
    up(sc).save(ART / "scale-test.png")


def build_sprites(sprites):
    out = ART / "sprites"
    out.mkdir(exist_ok=True)
    for s in sprites:
        im = sprite_image(s)
        im.save(out / f"{s['id']}.png")
        up(im).save(out / f"{s['id']}@4x.png")
    # contact sheet: 6 per row, 20x20 cells, temps centered
    cols, cell, pad = 6, 20, 4
    rows = (len(sprites) + cols - 1) // cols
    sheet = Image.new("RGBA", (cols * (cell + pad) + pad, rows * (cell + pad) + pad), hexrgba("#E9DFC7"))
    for i, s in enumerate(sprites):
        im = sprite_image(s)
        x = pad + (i % cols) * (cell + pad) + (cell - im.width) // 2
        y = pad + (i // cols) * (cell + pad) + (cell - im.height) // 2
        sheet.paste(im, (x, y), im)
    up(sheet, 6).save(ART / "cast-contact-sheet.png")


def main():
    data = json.loads((ART / "sprites.json").read_text())
    sprites = data["sprites"]
    build_sprites(sprites)
    tiles = build_tileset()
    build_scale_test(tiles, sprites)
    print("rendered", len(sprites), "sprites,", len(TILES), "tiles")


if __name__ == "__main__":
    main()
