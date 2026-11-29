import sys
import os
sys.path.insert(0, os.path.dirname(__file__))
from pdf_utils import KDBPdf

doc = KDBPdf("kdb+/q  |  Each Left, Each Right & Each Both")

# ── Concept ───────────────────────────────────────────────────────────────────
doc.section("What are Each Left, Each Right and Each Both?")
doc.body(
    "Imagine pairing every symbol in a list with the same date, or combining "
    "two price lists element by element. Rather than writing a loop, "
    "q has three iterators built in for exactly this:"
)

doc.section("Syntax")
doc.highlighted_code_block([
    "x f\\: y    / Each Left  -- for each xi: f[xi; y]",
    "x f/: y    / Each Right -- for each yi: f[x;  yi]",
    "x f'  y    / Each Both  -- pairwise:    f[xi; yi]",
])

doc.note_box([
    "\\: leans left  -> iterates left, right stays fixed.",
    "/: leans right -> iterates right, left stays fixed.",
    "Each Both (') requires both lists to be the same length.",
])

doc.divider()

# ── Examples ──────────────────────────────────────────────────────────────────
doc.section("Examples")
doc.highlighted_code_block([
    "/ Each Left & Right  --  sym / date",
    "syms: `AAPL`GOOG`MSFT",
    "date: 2024.12.31",
    "syms ,\\: date",
    "/ (`AAPL 2024.12.31;`GOOG 2024.12.31;`MSFT 2024.12.31)",
    "date ,/: syms",
    "/ (2024.12.31 `AAPL;2024.12.31 `GOOG;2024.12.31 `MSFT)",
    "",
    "/ Each Both  --  bids / asks",
    "bids: 182.48 140.19 415.77",
    "asks: 182.53 140.24 415.83",
    "bids ,' asks",
    "/ (182.48 182.53; 140.19 140.24; 415.77 415.83)",
])

doc.save(os.path.join(os.path.dirname(__file__), "each_explainer.pdf"))
