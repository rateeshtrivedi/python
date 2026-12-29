"""Makes 50 more dummy receipts (serial 701 to 750) of the same 13 expense types, all in
one folder, together with receipts.csv and expense_statements_50.xlsx."""
import random
import tempfile
from pathlib import Path

import make_500_receipts as earlier
from make_all_receipts import make_batch
from make_excel import make_excel

OUT = Path(__file__).parent / "receipts_50"
FIRST_SERIAL = 701
VARYING = ("Travel", "Utilities")

if __name__ == "__main__":
    # Repeat the earlier 500 in a temporary folder first, so that every shop
    # keeps the address and prices it already has there
    with tempfile.TemporaryDirectory() as temp:
        make_batch(earlier.KINDS, 500, Path(temp) / "old", earlier.FIRST_SERIAL,
                   one_folder=True, varying=VARYING)
    random.seed(50)              # same receipts every time the program runs
    make_batch(earlier.KINDS, 50, OUT, FIRST_SERIAL, one_folder=True, varying=VARYING)
    make_excel(OUT / "receipts.csv", OUT / "expense_statements_50.xlsx", FIRST_SERIAL)
