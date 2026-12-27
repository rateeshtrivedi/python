"""Draws dummy expense receipts (PNG) for the Daily Life Expense Tracker project."""
from PIL import Image, ImageDraw, ImageFont

FONT_DIR = "/usr/share/fonts/truetype/dejavu/"
W, H, M = 900, 1240, 60          # width, height, margin
INK, GREY, LINE = "#1f2933", "#66717d", "#cfd6dd"


def font(size, bold=False):
    name = "DejaVuSans-Bold.ttf" if bold else "DejaVuSans.ttf"
    return ImageFont.truetype(FONT_DIR + name, size)


def draw_receipt(r, path):
    """r is a dictionary with the receipt details; saves the picture at path."""
    total = r["qty"] * r["rate"]
    img = Image.new("RGB", (W, H), "white")
    d = ImageDraw.Draw(img)

    def text(x, y, s, size=24, bold=False, fill=INK, anchor="la"):
        d.text((x, y), s, font=font(size, bold), fill=fill, anchor=anchor)

    # Shop header
    d.rectangle((0, 0, W, 190), fill=r["color"])
    text(W / 2, 70, r["shop"], 42, True, "white", "mm")
    text(W / 2, 130, r["address"], 22, False, "white", "mm")

    # Receipt details
    text(W / 2, 240, "PAYMENT RECEIPT", 30, True, anchor="mm")
    y = 300
    for label, value in (("Receipt No.", r["no"]), ("Date", r["date"]),
                         ("Received From", r["customer"]),
                         ("Expense Type", r["category"]),
                         ("Payment Mode", r["mode"])):
        text(M, y, label, fill=GREY)
        text(330, y, value, bold=True)
        y += 50

    # Item table
    y = 580
    d.rectangle((M, y, W - M, y + 54), fill="#eef1f4")
    row = y + 27
    text(M + 20, row, "Item", 22, True, anchor="lm")
    text(500, row, "Qty", 22, True, anchor="mm")
    text(670, row, "Rate (₹)", 22, True, anchor="rm")
    text(W - M - 20, row, "Amount (₹)", 22, True, anchor="rm")
    row += 65
    text(M + 20, row, r["item"], anchor="lm")
    text(500, row, str(r["qty"]), anchor="mm")
    text(670, row, f"{r['rate']:,.2f}", anchor="rm")
    text(W - M - 20, row, f"{total:,.2f}", anchor="rm")
    d.line((M, 715, W - M, 715), fill=LINE, width=2)

    text(M + 20, 765, "TOTAL PAID", 30, True, anchor="lm")
    text(W - M - 20, 765, f"₹ {total:,.2f}", 36, True, r["color"], "rm")

    # Remarks
    d.rounded_rectangle((M, 840, W - M, 975), 12, outline=LINE, width=2)
    text(M + 20, 860, "Remarks", 20, True, GREY)
    text(M + 20, 910, f"I paid {total} Rs for {r['item']}", 28, True)

    text(W / 2, 1060, "Thank you! Visit again.", 24, anchor="mm")
    d.line((M, 1120, W - M, 1120), fill=LINE, width=2)
    text(W / 2, 1160, "Dummy receipt - created for a school project", 18,
         fill=GREY, anchor="mm")
    img.save(path)


if __name__ == "__main__":
    draw_receipt({
        "shop": "Swad Sagar Restaurant", "address": "Shop 14, Main Market, New Delhi",
        "no": "FD-0001", "date": "14-03-2026", "customer": "Aarav Mehta",
        "category": "Food", "mode": "UPI",
        "item": "Veg Thali", "qty": 2, "rate": 180, "color": "#b4431f",
    }, "sample_receipt.png")
