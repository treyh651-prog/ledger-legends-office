"""Write the superseded v1 room layout (the first 3/4 mockup) to reference/. The current floor plan is v2 in docs/OFFICE.md.

Coordinates are in mockup pixels (1600 x 1040 canvas). Treat them as relative
proportions; the real scene snaps rooms to the 16 px tile grid.
Usage: python3 tools/render_layout.py <repo root>
"""
import json
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

ROOT = Path(sys.argv[1] if len(sys.argv) > 1 else ".")

ROOMS = [
    {"id": "lift", "name": "Elevator", "x": 40, "y": 40, "w": 300, "h": 200, "floor": "wood",
     "purpose": "Onboarding, imports, shift change, hires and firings"},
    {"id": "waiting", "name": "Waiting room", "x": 40, "y": 240, "w": 300, "h": 380, "floor": "wood",
     "purpose": "Blocked on the client; outbox tray and days-waiting clock"},
    {"id": "breakdown", "name": "Breakdown Room", "x": 40, "y": 620, "w": 300, "h": 380, "floor": "crashout",
     "purpose": "Software broke; the only red on the floor"},
    {"id": "staff", "name": "Staff floor", "x": 340, "y": 40, "w": 860, "h": 680, "floor": "wood",
     "purpose": "Desks; back wall has window, logo, Hall of Legends, close board"},
    {"id": "break", "name": "Break room", "x": 340, "y": 720, "w": 860, "h": 280, "floor": "breakroom",
     "purpose": "Coffee, cooler, microwave, ping-pong, fridge, couch; antics"},
    {"id": "review", "name": "Review office", "x": 1200, "y": 40, "w": 360, "h": 400, "floor": "wood",
     "purpose": "Two gold-trimmed boss desks on a purple rug; review queue"},
    {"id": "watchtower", "name": "Watchtower", "x": 1200, "y": 440, "w": 360, "h": 220, "floor": "wood",
     "purpose": "Anomalies; bell rings, folder goes to the Review office"},
    {"id": "archive", "name": "Archive", "x": 1200, "y": 660, "w": 360, "h": 340, "floor": "wood",
     "purpose": "Closed months; ledger shelves and the vault door"},
]
FLOOR = {"wood": "#C9B28A", "crashout": "#E3B9B4", "breakroom": "#D8D2C4"}


def main():
    (ROOT / "reference" / "v1-layout.json").write_text(json.dumps({
        "canvas": {"w": 1600, "h": 1040, "units": "mockup px"},
        "camera": "3/4 top-down; each room shows its back wall (dark blue, gold trim) at the top",
        "rooms": ROOMS,
    }, indent=2))
    img = Image.new("RGB", (1600, 1040), "#0F1A33")
    d = ImageDraw.Draw(img)
    try:
        font = ImageFont.truetype("DejaVuSans-Bold.ttf", 22)
        small = ImageFont.truetype("DejaVuSans.ttf", 15)
    except OSError:
        font = small = ImageFont.load_default()
    for r in ROOMS:
        x0, y0, x1, y1 = r["x"], r["y"], r["x"] + r["w"], r["y"] + r["h"]
        d.rectangle([x0, y0, x1, y1], fill=FLOOR[r["floor"]], outline="#14213D", width=12)
        d.rectangle([x0 + 12, y0 + 12, x1 - 12, y0 + 76], fill="#3A1F2A" if r["id"] == "breakdown" else "#1B2A4A")
        d.rectangle([x0 + 12, y0 + 71, x1 - 12, y0 + 76], fill="#C0392B" if r["id"] == "breakdown" else "#D4A84B")
        d.text((x0 + 24, y0 + 30), r["name"], fill="#FF6B5E" if r["id"] == "breakdown" else "#D4A84B", font=font)
        d.multiline_text((x0 + 24, y0 + 96), wrap(r["purpose"], max(18, r["w"] // 9)), fill="#1B2A4A", font=small, spacing=4)
    img.save(ROOT / "reference" / "v1-floor-plan.png")
    print("wrote reference/v1-layout.json and reference/v1-floor-plan.png")


def wrap(text, n):
    words, lines, cur = text.split(), [], ""
    for w in words:
        if len(cur) + len(w) + 1 > n:
            lines.append(cur)
            cur = w
        else:
            cur = (cur + " " + w).strip()
    lines.append(cur)
    return "\n".join(lines)


if __name__ == "__main__":
    main()
