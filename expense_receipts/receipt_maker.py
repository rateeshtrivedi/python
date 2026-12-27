"""Draws printed-bill style receipts (PNG) for the Daily Life Expense Tracker project."""
from PIL import Image, ImageDraw, ImageFont

FONT_DIR = "/usr/share/fonts/truetype/liberation/"
W, M = 1000, 60                  # width, margin
PAPER, INK = "#f7f6f2", "#33363a"


def font(size, bold=False):
    name = "LiberationSans-Bold.ttf" if bold else "LiberationSans-Regular.ttf"
    return ImageFont.truetype(FONT_DIR + name, size)


def draw_receipt(r, path):
    """r is a dictionary with the receipt details; saves the picture at path."""
    height = 1250 + 64 * len(r["items"])
    img = Image.new("RGB", (W, height), PAPER)
    d = ImageDraw.Draw(img)

    def text(x, y, s, size=34, bold=False, anchor="lm"):
        d.text((x, y), s, font=font(size, bold), fill=INK, anchor=anchor)

    def rule(y, width=3):
        d.line((M, y, W - M, y), fill=INK, width=width)

    # Shop name and address
    text(W / 2, 80, r["shop"], 42, True, "mm")
    y = 145
    for line in r["address"]:
        text(W / 2, y, line, 36, anchor="mm")
        y += 52
    text(W / 2, y + 20, "INVOICE", 44, True, "mm")

    # Bill details: two columns of (label, value)
    y += 75
    rule(y)
    y += 45
    for left, right in zip(r["left"], r["right"]):
        for x, colon, (label, value) in ((M, 232, left), (585, 735, right)):
            text(x, y, label, bold=True)
            text(colon, y, ":")
            text(colon + 30, y, value)
        y += 58

    # Item table
    rule(y)
    y += 50
    text(M, y, "DESCRIPTION", bold=True)
    text(570, y, "QTY", bold=True, anchor="rm")
    text(740, y, "RATE", bold=True, anchor="rm")
    text(W - M, y, "AMOUNT", bold=True, anchor="rm")
    y += 48
    rule(y)
    y += 42
    total = 0
    for name, qty, rate in r["items"]:
        text(M, y, name)
        text(570, y, f"{qty:.2f}", anchor="rm")
        text(740, y, f"{rate:.2f}", anchor="rm")
        text(W - M, y, f"{qty * rate:.2f}", anchor="rm")
        total += qty * rate
        y += 64

    rule(y)
    y += 48
    text(300, y, "NET AMOUNT", 42, True)
    text(W - M, y, f"Rs. {total}", 42, True, "rm")
    y += 48
    rule(y, 5)
    y += 130
    rule(y)
    y += 110
    rule(y)
    text(W / 2, y + 60, "THANKING YOU.. VISIT AGAIN...", 38, anchor="mm")
    img.crop((0, 0, W, y + 130)).quantize(16).save(path, optimize=True)


if __name__ == "__main__":
    draw_receipt({
        "shop": "Swad Sagar Restaurant",
        "address": ["Shop 14, Main Market", "New Delhi"],
        "left": [("No", "B140326-37"), ("Table", "A4"), ("User", "Aarav")],
        "right": [("Date", "14/03/26"), ("Time", "8:15PM"), ("Pax", "2")],
        "items": [("Veg Thali", 2, 180), ("Masala Dosa", 1, 120),
                  ("Onion Pakoda", 1, 90), ("Sweet Lassi", 2, 60)],
    }, "sample_receipt.png")
