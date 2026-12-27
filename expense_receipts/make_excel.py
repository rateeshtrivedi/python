"""Makes expense_statements.xlsx (Serial No., Expense Type, Statement) from receipts.csv."""
import csv
from pathlib import Path

from openpyxl import Workbook
from openpyxl.styles import Alignment, Font, PatternFill

HERE = Path(__file__).parent


def join_items(text):
    """'Gel Pen x1 @ 16; Notebook x2 @ 50' becomes 'Gel Pen and Notebook'."""
    names = [part.rsplit(" x", 1)[0] for part in text.split("; ")]
    if len(names) == 1:
        return names[0]
    return ", ".join(names[:-1]) + " and " + names[-1]


wb = Workbook()
ws = wb.active
ws.title = "Expenses"
ws.append(["Serial No.", "Expense Type (Label)", "Statement"])
with open(HERE / "receipts" / "receipts.csv", newline="") as f:
    for serial, r in enumerate(csv.DictReader(f), 1):
        ws.append([serial, r["expense_type"],
                   f"I Paid {r['total_rs']} Rs. for {join_items(r['items'])}"])

for cell in ws[1]:
    cell.font = Font(bold=True, color="FFFFFF")
    cell.fill = PatternFill("solid", fgColor="1F4E78")
for column, width in (("A", 12), ("B", 24), ("C", 95)):
    ws.column_dimensions[column].width = width
for cell in ws["A"]:
    cell.alignment = Alignment(horizontal="center")
ws.freeze_panes = "A2"
ws.auto_filter.ref = ws.dimensions
wb.save(HERE / "expense_statements.xlsx")
