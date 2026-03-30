"""
generate_sample_invoice.py
──────────────────────────
Creates a realistic synthetic invoice PNG using Pillow only.
Run: python generate_sample_invoice.py
Output: data/invoices/sample_invoice.png
"""

from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

OUTPUT_PATH = Path(__file__).parent / "data" / "invoices" / "sample_invoice.png"


def make_invoice() -> None:
    W, H = 850, 1100
    BG = (255, 255, 255)
    DARK = (30, 30, 30)
    ACCENT = (41, 98, 255)
    LIGHT = (240, 242, 248)
    MUTED = (100, 100, 120)

    img = Image.new("RGB", (W, H), BG)
    draw = ImageDraw.Draw(img)

    # Try to use a nice system font; fall back to default
    try:
        font_lg  = ImageFont.truetype("arial.ttf", 32)
        font_md  = ImageFont.truetype("arial.ttf", 20)
        font_sm  = ImageFont.truetype("arial.ttf", 16)
        font_hd  = ImageFont.truetype("arialbd.ttf", 22)
    except OSError:
        font_lg = font_md = font_sm = font_hd = ImageFont.load_default()

    # ── Header bar ────────────────────────────────────────────────────────────
    draw.rectangle([0, 0, W, 90], fill=ACCENT)
    draw.text((40, 20), "ABC ELECTRONICS LTD.", fill="white", font=font_lg)
    draw.text((40, 60), "123 Innovation Drive, Tech City, TX 75001", fill=(200, 210, 255), font=font_sm)

    # ── Company info (right) ──────────────────────────────────────────────────
    draw.text((560, 20), "Tel: +1 (555) 987-6543", fill=(200, 210, 255), font=font_sm)
    draw.text((560, 40), "email: billing@abcelectronics.com", fill=(200, 210, 255), font=font_sm)
    draw.text((560, 60), "www.abcelectronics.com", fill=(200, 210, 255), font=font_sm)

    # ── INVOICE title ─────────────────────────────────────────────────────────
    draw.text((40, 115), "INVOICE", fill=ACCENT, font=font_lg)

    # ── Invoice meta ──────────────────────────────────────────────────────────
    draw.rectangle([530, 105, W - 30, 220], fill=LIGHT)
    draw.text((545, 115), "Invoice Number:", fill=MUTED, font=font_sm)
    draw.text((700, 115), "INV-2026-001", fill=DARK, font=font_hd)
    draw.text((545, 145), "Invoice Date:", fill=MUTED, font=font_sm)
    draw.text((700, 145), "2026-03-10", fill=DARK, font=font_hd)
    draw.text((545, 175), "Due Date:", fill=MUTED, font=font_sm)
    draw.text((700, 175), "2026-04-10", fill=DARK, font=font_hd)
    draw.text((545, 205), "PO Number:", fill=MUTED, font=font_sm)
    draw.text((700, 205), "PO-8821", fill=DARK, font=font_hd)

    # ── Bill To ───────────────────────────────────────────────────────────────
    draw.text((40, 145), "Bill To:", fill=MUTED, font=font_sm)
    draw.text((40, 168), "Global Tech Corp", fill=DARK, font=font_hd)
    draw.text((40, 192), "456 Enterprise Ave, Suite 200", fill=DARK, font=font_sm)
    draw.text((40, 212), "New York, NY 10001", fill=DARK, font=font_sm)
    draw.text((40, 232), "contact@globaltech.io", fill=DARK, font=font_sm)

    # ── Line separator ────────────────────────────────────────────────────────
    draw.line([30, 265, W - 30, 265], fill=ACCENT, width=2)

    # ── Table Header ──────────────────────────────────────────────────────────
    draw.rectangle([30, 275, W - 30, 305], fill=ACCENT)
    cols = [("DESCRIPTION", 45), ("QTY", 430), ("UNIT PRICE", 510), ("AMOUNT", 670)]
    for label, x in cols:
        draw.text((x, 283), label, fill="white", font=font_sm)

    # ── Table rows ────────────────────────────────────────────────────────────
    items = [
        ("USB-C Hub 7-Port (Model HB-700)",     "2",  "$45.00",   "$90.00"),
        ("4K Monitor Stand Adjustable",          "1",  "$120.00",  "$120.00"),
        ("Mechanical Keyboard (MX Blue)",        "3",  "$85.00",   "$255.00"),
        ("Wireless Mouse Pro",                   "2",  "$37.50",   "$75.00"),
        ("HDMI 2.1 Cable (2m)",                  "5",  "$12.00",   "$60.00"),
    ]
    y = 315
    for i, (desc, qty, unit, total) in enumerate(items):
        row_bg = BG if i % 2 == 0 else LIGHT
        draw.rectangle([30, y - 3, W - 30, y + 23], fill=row_bg)
        draw.text((45,  y), desc,  fill=DARK, font=font_sm)
        draw.text((430, y), qty,   fill=DARK, font=font_sm)
        draw.text((510, y), unit,  fill=DARK, font=font_sm)
        draw.text((670, y), total, fill=DARK, font=font_sm)
        y += 32

    # ── Subtotals ──────────────────────────────────────────────────────────────
    y += 20
    draw.line([30, y, W - 30, y], fill=(200, 200, 210), width=1)
    y += 10
    draw.text((500, y), "Subtotal:",          fill=MUTED, font=font_sm)
    draw.text((670, y), "$600.00",            fill=DARK,  font=font_md)
    y += 30
    draw.text((500, y), "Tax (8%):",          fill=MUTED, font=font_sm)
    draw.text((670, y), "$48.00",             fill=DARK,  font=font_md)
    y += 30
    draw.text((500, y), "Shipping:",          fill=MUTED, font=font_sm)
    draw.text((670, y), "$0.00",              fill=DARK,  font=font_md)
    y += 35
    draw.rectangle([490, y - 5, W - 30, y + 38], fill=ACCENT)
    draw.text((500, y), "TOTAL AMOUNT:",      fill="white", font=font_hd)
    draw.text((670, y), "$648.00",            fill="white", font=font_lg)
    y += 60

    # ── Payment info ──────────────────────────────────────────────────────────
    draw.text((40, y), "Payment Terms:", fill=MUTED, font=font_sm)
    draw.text((160, y), "Net 30 Days",   fill=DARK,  font=font_md)
    y += 30
    draw.text((40, y), "Bank: First National Bank | Account: 4521-8834 | Routing: 021000021", fill=MUTED, font=font_sm)

    # ── Footer ────────────────────────────────────────────────────────────────
    draw.rectangle([0, H - 60, W, H], fill=LIGHT)
    draw.text((40, H - 50), "Thank you for your business! Questions? billing@abcelectronics.com | +1 (555) 987-6543",
              fill=MUTED, font=font_sm)
    draw.text((40, H - 28), "ABC Electronics Ltd. | VAT ID: US-TAX-88234 | www.abcelectronics.com",
              fill=MUTED, font=font_sm)

    # ── Save ──────────────────────────────────────────────────────────────────
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    img.save(OUTPUT_PATH, "PNG", dpi=(150, 150))
    print(f"Sample invoice saved to: {OUTPUT_PATH.resolve()}")


if __name__ == "__main__":
    make_invoice()
