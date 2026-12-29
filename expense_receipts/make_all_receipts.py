"""Makes 200 dummy receipts, sorted into one folder per expense type,
plus receipts.csv with the details of every receipt."""
import csv
import random
import shutil
from datetime import date, timedelta
from pathlib import Path

from receipt_maker import draw_receipt, font

random.seed(2026)                # same receipts every time the program runs
COUNT = 200
OUT = Path(__file__).parent / "receipts"
FIRST_DAY, LAST_DAY = date(2026, 1, 1), date(2026, 12, 26)

FIRST = ["Aarav", "Diya", "Vihaan", "Ananya", "Kabir", "Isha", "Rohan", "Meera",
         "Arjun", "Sneha", "Dev", "Pooja", "Nikhil", "Kavya", "Manav", "Riya",
         "Sahil", "Tara", "Yash", "Neha"]
LAST = ["Mehta", "Sharma", "Verma", "Nair", "Gupta", "Iyer", "Singh", "Joshi",
        "Reddy", "Patel", "Das", "Kapoor", "Rao", "Bose", "Malhotra"]
AREAS = ["Main Market", "Station Road", "Gandhi Marg", "Lake View Road",
         "Sector 9 Market", "Temple Road", "Park Street", "Nehru Chowk"]
CITIES = ["New Delhi", "Gurugram", "Noida", "Jaipur", "Pune", "Lucknow",
          "Bhopal", "Chandigarh"]


def pick(*options):
    return lambda qty: random.choice(options)


def main_qty(qty):               # e.g. Nights = quantity of the room item
    return str(qty)


def room(qty):
    return str(random.choice([1, 2, 3]) * 100 + random.randint(1, 15))


def number(low, high):
    return lambda qty: str(random.randint(low, high))


doctor = pick("Dr. S. Rao", "Dr. P. Nair", "Dr. A. Bose", "Dr. M. Iyer")

# Each kind of shop: names, label for the person, one extra label on each side,
# opening hours, main items and extra items.
# An item is (name, lowest rate, highest rate, highest quantity).
KINDS = {
    "Accommodation": [
        (["Neelkanth Guest House", "Hotel Sunehri Palace", "Shanti Kunj Lodge"],
         "Guest", ("Room", room), ("Nights", main_qty), (8, 12),
         [("Standard Room", 900, 1500, 4), ("Deluxe Room", 1600, 2800, 3)],
         [("Breakfast", 100, 180, 4), ("Extra Bed", 300, 500, 1),
          ("Room Heater", 150, 250, 2), ("Parking", 50, 100, 2)]),
        (["Vidya Niwas Hostel", "Apna Aangan PG", "Green Leaf PG"],
         "Tenant", ("Room", room), ("Months", main_qty), (9, 19),
         [("Single Room Rent", 7000, 11000, 1), ("Shared Room Rent", 4500, 6500, 2)],
         [("Electricity Charges", 400, 900, 1), ("Mess Charges", 2500, 3500, 1),
          ("Wi-Fi Charges", 200, 400, 1), ("Water Charges", 100, 250, 1)]),
    ],
    "Education": [
        (["Gyan Deep Book Store", "Saraswati Stationers", "Akshar Book Depot"],
         "Student", ("Class", pick("IX", "X", "XI", "XII")),
         ("Counter", number(1, 4)), (10, 20),
         [("AI Textbook", 280, 450, 1), ("Maths Textbook", 300, 500, 1),
          ("Physics Guide", 350, 600, 1), ("Sample Paper Book", 250, 420, 2)],
         [("Notebook", 40, 80, 6), ("Gel Pen", 10, 25, 10), ("Geometry Box", 120, 220, 1),
          ("Practical File", 60, 110, 3), ("Chart Paper", 10, 20, 5)]),
        (["Lakshya Coaching Point", "Bright Path Classes", "Code Kids Academy"],
         "Student", ("Class", pick("IX", "X", "XI", "XII")),
         ("Batch", pick("A", "B", "C")), (15, 19),
         [("Monthly Tuition Fee", 1500, 3500, 2), ("Python Course Fee", 2000, 4000, 1),
          ("Crash Course Fee", 2500, 5000, 1)],
         [("Study Material", 300, 700, 1), ("Test Series", 400, 900, 1),
          ("ID Card", 50, 100, 1)]),
    ],
    "Food": [
        (["Swad Sagar Restaurant", "Tandoori Aangan", "Dakshin Rasoi"],
         "User", ("Table", pick("A1", "A4", "B2", "B5", "C3")),
         ("Pax", number(1, 5)), (12, 22),
         [("Veg Thali", 160, 260, 3), ("Paneer Butter Masala", 220, 320, 2),
          ("Masala Dosa", 90, 150, 3), ("Veg Biryani", 160, 250, 2)],
         [("Butter Naan", 35, 60, 6), ("Onion Pakoda", 80, 130, 2),
          ("Sweet Lassi", 50, 90, 3), ("Gulab Jamun", 40, 80, 3), ("Raita", 50, 90, 2)]),
        (["Chai Chaupal Cafe", "Filter Kaapi Corner", "Snack Junction"],
         "User", ("Table", pick("1", "2", "3", "4", "5", "6")),
         ("Pax", number(1, 4)), (8, 21),
         [("Veg Sandwich", 70, 130, 3), ("Veg Burger", 70, 140, 3),
          ("Chole Bhature", 90, 150, 2), ("Hakka Noodles", 110, 180, 2)],
         [("Masala Chai", 20, 40, 4), ("Cold Coffee", 80, 140, 3), ("Samosa", 15, 30, 4),
          ("French Fries", 70, 120, 2), ("Fresh Lime Soda", 50, 80, 3)]),
    ],
    "Health": [
        (["Shakti Fitness Gym", "Prana Yoga Studio", "Fit Nagar Club"],
         "Member", ("Plan", pick("Silver", "Gold")), ("Batch", pick("Morning", "Evening")),
         (6, 20),
         [("Gym Membership (1 Mth)", 900, 2000, 1), ("Yoga Classes (1 Mth)", 800, 1800, 1),
          ("Zumba Classes (1 Mth)", 1000, 2000, 1)],
         [("Diet Consultation", 300, 700, 1), ("Locker Charges", 100, 200, 1),
          ("Registration Fee", 200, 500, 1), ("Steam Bath", 150, 300, 2)]),
        (["Poshan Health Store", "Nutri Basket", "Swasth Jeevan Store"],
         "Customer", ("Counter", number(1, 4)), ("Bags", number(1, 3)), (10, 20),
         [("Protein Powder 500g", 700, 1400, 1), ("Multivitamin Pack", 300, 600, 2),
          ("Yoga Mat", 400, 900, 1), ("Skipping Rope", 150, 350, 1)],
         [("Oats 1kg", 150, 230, 2), ("Honey 500g", 180, 300, 1), ("Green Tea Pack", 140, 260, 2),
          ("Almonds 250g", 220, 330, 2), ("Shaker Bottle", 150, 300, 1)]),
    ],
    "Laundry": [
        (["Ujala Dry Cleaners", "Safed Laundry House", "Quick Wash Laundry",
          "Chamak Dhobi Ghar", "Fresh Fold Laundry"],
         "Customer", ("Tag", number(101, 899)), ("Days", number(1, 4)), (9, 20),
         [("Shirt Wash & Iron", 25, 50, 8), ("Trouser Wash & Iron", 30, 60, 6),
          ("Wash & Fold (per kg)", 60, 100, 6), ("Suit Dry Clean", 250, 400, 2)],
         [("Saree Dry Clean", 150, 280, 2), ("Bedsheet Wash", 50, 90, 4),
          ("Blanket Dry Clean", 200, 350, 2), ("Steam Iron Only", 10, 20, 10),
          ("Curtain Wash", 80, 140, 4), ("Stain Removal", 40, 90, 2)]),
    ],
    "Medical": [
        (["Sanjeevani Medicos", "Jeevan Dhara Pharmacy", "Arogya Medical Store"],
         "Patient", ("Counter", number(1, 3)), ("Doctor", doctor), (9, 21),
         [("Paracetamol Strip", 15, 35, 3), ("Cough Syrup", 80, 150, 2),
          ("Antibiotic Strip", 90, 220, 2), ("Antacid Strip", 25, 60, 2)],
         [("ORS Sachet", 18, 25, 6), ("Bandage Roll", 25, 60, 3), ("Thermometer", 120, 250, 1),
          ("Pain Relief Gel", 90, 160, 1), ("Antiseptic Liquid", 70, 150, 1)]),
        (["Navjeevan Clinic", "Sukhmani Health Clinic", "Param Diagnostic Lab"],
         "Patient", ("Token", number(1, 40)), ("Doctor", doctor), (9, 19),
         [("Doctor Consultation", 300, 800, 1), ("Dental Check-up", 300, 700, 1),
          ("Eye Check-up", 200, 500, 1)],
         [("Blood Test (CBC)", 250, 450, 1), ("Sugar Test", 60, 150, 1), ("X-Ray", 300, 600, 1),
          ("Dressing Charges", 100, 250, 1), ("Injection Charges", 50, 150, 1)]),
    ],
    "Personal Care": [
        (["Roop Sagar Salon", "Style Studio Salon", "Nayi Chamak Parlour"],
         "Customer", ("Chair", number(1, 8)), ("Staff", pick("Asha", "Imran", "Lata", "Vikas")),
         (10, 20),
         [("Haircut", 100, 350, 1), ("Facial", 400, 900, 1), ("Hair Spa", 500, 1000, 1)],
         [("Head Massage", 100, 250, 1), ("Shampoo Wash", 80, 180, 1), ("Manicure", 250, 450, 1),
          ("Pedicure", 300, 550, 1), ("Eyebrow Threading", 40, 80, 1)]),
        (["Sundar Beauty Store", "Daily Glow Mart", "Nikhar Cosmetics"],
         "Customer", ("Counter", number(1, 4)), ("Bags", number(1, 2)), (10, 21),
         [("Shampoo 340ml", 180, 350, 2), ("Face Wash", 100, 220, 2),
          ("Body Lotion", 160, 340, 1), ("Sunscreen", 220, 450, 1)],
         [("Bath Soap", 35, 70, 6), ("Toothpaste", 60, 130, 2), ("Toothbrush", 25, 60, 4),
          ("Deodorant", 170, 280, 1), ("Hair Oil", 90, 190, 1), ("Comb", 20, 60, 2)]),
    ],
}

rates, addresses = {}, {}        # a shop keeps the same prices and address


def buy(shop, item):
    name, low, high, most = item
    if (shop, name) not in rates:
        step = 50 if high >= 1000 else 10 if high >= 100 else 5 if high >= 40 else 1
        rates[shop, name] = random.randrange(low, high + 1, step)
    return name, random.randint(1, most), rates[shop, name]


def make_receipt(kind, serial):
    shops, who, left, right, hours, mains, extras = kind
    shop = random.choice(shops)
    if shop not in addresses:
        addresses[shop] = [f"Shop {random.randint(1, 60)}, {random.choice(AREAS)}",
                           random.choice(CITIES)]
    items = [buy(shop, random.choice(mains))]
    items += [buy(shop, x) for x in random.sample(extras, random.randint(0, 3))]
    day = FIRST_DAY + timedelta(days=random.randint(0, (LAST_DAY - FIRST_DAY).days))
    hour, minute = random.randint(hours[0], hours[1] - 1), random.randint(0, 59)
    person = f"{random.choice(FIRST)} {random.choice(LAST)}"
    qty = items[0][1]
    return {
        "shop": shop, "address": addresses[shop], "items": items,
        "left": [("No", f"B{day:%d%m%y}-{serial}"), (left[0], left[1](qty)), (who, person)],
        "right": [("Date", f"{day:%d/%m/%y}"),
                  ("Time", f"{(hour - 1) % 12 + 1}:{minute:02d}{'AM' if hour < 12 else 'PM'}"),
                  (right[0], right[1](qty))],
    }, day, person


def make_batch(all_kinds, total, out, first_serial=1, one_folder=False, varying=()):
    """Draws `total` receipts split equally between the types, and writes receipts.csv.
    Types in `varying` get fresh prices on every receipt (for example utility bills)."""
    shutil.rmtree(out, ignore_errors=True)
    out.mkdir(parents=True)
    rows = []
    for t, (category, kinds) in enumerate(all_kinds.items()):
        label = category.replace(" ", "_")
        folder = out if one_folder else out / label
        folder.mkdir(exist_ok=True)
        # if the total does not divide equally, the first few types get one extra
        count = total // len(all_kinds) + (t < total % len(all_kinds))
        for i in range(1, count + 1):
            serial = first_serial + len(rows)
            if category in varying:
                shops = {shop for kind in kinds for shop in kind[0]}
                for key in [k for k in rates if k[0] in shops]:
                    del rates[key]
            r, day, person = make_receipt(kinds[i % len(kinds)], serial)
            assert font(42, True).getlength(r["shop"]) < 880
            assert all(font(34).getlength(n) < 420 for n, _, _ in r["items"])
            assert all(font(34).getlength(v) < 315 for _, v in r["left"])
            assert all(font(34).getlength(v) < 175 for _, v in r["right"])
            path = folder / (f"{label}_{serial}.png" if one_folder else f"{label}_{i:02d}.png")
            draw_receipt(r, path)
            rows.append([path.relative_to(out).as_posix(), category, r["shop"],
                         r["address"][1], person, r["left"][0][1], day.isoformat(),
                         r["right"][1][1],
                         "; ".join(f"{n} x{q} @ {p}" for n, q, p in r["items"]),
                         sum(q * p for _, q, p in r["items"])])
    with open(out / "receipts.csv", "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["file", "expense_type", "shop", "city", "name", "bill_no",
                    "date", "time", "items", "total_rs"])
        w.writerows(rows)


if __name__ == "__main__":
    make_batch(KINDS, COUNT, OUT)
