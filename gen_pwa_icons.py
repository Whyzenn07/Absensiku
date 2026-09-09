"""Generate PWA icons for AbsensiKu."""
from PIL import Image, ImageDraw
import os

def make_qr_icon(size, padding_ratio=0.12, bg=(37,99,235), fg=(255,255,255)):
    img  = Image.new("RGBA", (size, size), bg)
    draw = ImageDraw.Draw(img)
    PAD  = int(size * padding_ratio)
    CELL = (size - PAD * 2) // 7

    def sq(col, row, span=1, color=fg):
        x = PAD + col * CELL
        y = PAD + row * CELL
        m = max(1, int(CELL * 0.06))
        draw.rectangle([x+m, y+m, x+CELL*span-m-1, y+CELL*span-m-1], fill=color)

    # Top-left finder
    for r in range(3):
        for c in range(3):
            sq(c, r)
    draw.rectangle([PAD+CELL+2, PAD+CELL+2, PAD+CELL*2-3, PAD+CELL*2-3], fill=bg)

    # Top-right finder
    for r in range(3):
        for c in range(4, 7):
            sq(c, r)
    draw.rectangle([PAD+CELL*5+2, PAD+CELL+2, PAD+CELL*6-3, PAD+CELL*2-3], fill=bg)

    # Bottom-left finder
    for r in range(4, 7):
        for c in range(3):
            sq(c, r)
    draw.rectangle([PAD+CELL+2, PAD+CELL*5+2, PAD+CELL*2-3, PAD+CELL*6-3], fill=bg)

    # Data cells
    for c, r in [(3,0),(5,0),(6,0),(3,1),(4,1),(3,2),(5,2),
                  (3,3),(4,3),(5,3),(6,3),(4,4),(6,4),
                  (3,5),(5,5),(3,6),(4,6),(6,6),(5,4)]:
        sq(c, r)

    # Timing strip
    for i in range(3, 7, 2):
        sq(i, 3)

    return img

def make_maskable(size):
    # Maskable: extra padding so QR not clipped by OS
    img  = Image.new("RGBA", (size, size), (37,99,235))
    draw = ImageDraw.Draw(img)
    # rounded rect background (just solid blue for simplicity)
    inner = make_qr_icon(int(size * 0.75), padding_ratio=0.1)
    offset = (size - inner.width) // 2
    img.paste(inner, (offset, offset), inner)
    return img

out_dir = os.path.join(os.path.dirname(__file__), "public", "icons")
os.makedirs(out_dir, exist_ok=True)

for fname, size, maskable in [
    ("icon-192.png",          192,  False),
    ("icon-512.png",          512,  False),
    ("icon-maskable-192.png", 192,  True),
    ("icon-maskable-512.png", 512,  True),
]:
    img = make_maskable(size) if maskable else make_qr_icon(size)
    img.save(os.path.join(out_dir, fname), "PNG")
    print(f"  OK {fname} ({size}x{size})")

print("Done.")
