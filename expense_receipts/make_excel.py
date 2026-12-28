"""Makes an Excel file (Serial No., Expense Type, Statement) from a receipts.csv file."""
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


def make_excel(csv_path, excel_path, first_serial=1):
    wb = Workbook()
    ws = wb.active
    ws.title = "Expenses"
    ws.append(["Serial No.", "Expense Type (Label)", "Statement"])
    with open(csv_path, newline="") as f:
        for serial, r in enumerate(csv.DictReader(f), first_serial):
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
    wb.save(excel_path)


if __name__ == "__main__":
    make_excel(HERE / "receipts" / "receipts.csv", HERE / "expense_statements.xlsx")
