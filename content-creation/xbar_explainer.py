import sys
import os
sys.path.insert(0, os.path.dirname(__file__))
from pdf_utils import KDBPdf

doc = KDBPdf("kdb+/q  |  xbar -- Bucket & Bin Operator")

# ── Page 1: Concept ───────────────────────────────────────────────────────────
doc.section("What is xbar?")
doc.body(
    "xbar is q's bucketing operator. Given a bucket width n and a list x, "
    "it rounds every element of x DOWN to the nearest multiple of n --placing "
    "each value in a fixed-width bin (or 'bar', hence the name).\n\n"
    "It is most commonly used in qSQL by clauses to group time-series data "
    "into uniform intervals: 1-minute OHLC bars, hourly summaries, daily rollups."
)

doc.section("Syntax")
doc.highlighted_code_block([
    "n xbar x",
])
doc.body(
    "n  -- the bucket width (integer, timespan, date, or any numeric type)\n"
    "x  -- a list of the same or compatible type\n\n"
    "xbar always rounds DOWN to the nearest multiple of n. It never rounds up."
)

doc.divider()
doc.section("Common Time Buckets")
doc.highlighted_code_block([
    "0D00:01:00 xbar time    / 1-minute bars",
    "0D00:05:00 xbar time    / 5-minute bars",
    "0D01:00:00 xbar time    / 1-hour bars",
    "1 xbar `date$time       / daily rollup",
])

doc.note_box([
    "xbar rounds DOWN: 09:47 in a 1-hour bucket lands at 09:00, not 10:00.",
    "Integers:    5 xbar 7  ->  5          5 xbar 10  ->  10",
    "Timestamps:  0D01:00:00 xbar 10:59  ->  10:00:00",
])

doc.divider()
doc.section("Why use xbar in queries?")
doc.body(
    "Raw tick data in kdb+ arrives at nanosecond precision. xbar lets you "
    "aggregate thousands of ticks into OHLC bars or period summaries with a "
    "single by clause --no looping, no intermediate tables. The bucketed "
    "timestamp becomes the natural group key, and all standard aggregates "
    "(sum, avg, first, last, max, min) work directly on top of it."
)

# ── Page 2: Example ───────────────────────────────────────────────────────────
doc.new_page()
doc.section("Example: 1-Hour Trade Summary")
doc.body("Five raw ticks for APL across the trading day:")

trade_headers = ["sym", "time", "price", "size"]
trade_col_w   = [20, 30, 22, 18]
trade_rows    = [
    ["APL", "09:15:00", "72", "3"],
    ["APL", "10:45:00", "84", "7"],
    ["APL", "10:55:00", "91", "2"],
    ["APL", "11:30:00", "63", "5"],
    ["APL", "13:10:00", "55", "8"],
]

y0 = doc.get_y()
doc.data_table(
    x0=10, y0=y0,
    label="trade",
    headers=trade_headers,
    col_w=trade_col_w,
    rows=trade_rows,
)
table_bottom = y0 + 7 + 9 + len(trade_rows) * 9
doc.set_y(table_bottom + 8)

doc.note_box([
    "Rows 2 & 3 (10:45 and 10:55) fall in the same 10:00 bucket --xbar merges them.",
    "Each unique bucket value becomes one row in the result.",
])

doc.section("Query  (from main.q)")
doc.highlighted_code_block([
    "select total_size: sum size, avg_price: avg price",
    "  by 0D01:00:00 xbar time, sym",
    "  from trade",
    "  where sym=`APL",
])

doc.section("Result")
result_headers = ["bucket  (xbar time)", "sym", "total_size", "avg_price"]
result_col_w   = [50, 20, 28, 28]
result_rows    = [
    ["09:00", "APL", "3",  "72.0"],
    ["10:00", "APL", "9",  "87.5"],
    ["11:00", "APL", "5",  "63.0"],
    ["13:00", "APL", "8",  "55.0"],
]
doc.result_table(headers=result_headers, col_w=result_col_w, rows=result_rows)
doc.body(
    "5 raw ticks collapse into 4 clean hourly bars. The 10:45 and 10:55 trades "
    "merge into the 10:00 bucket: total_size = 7+2 = 9, avg_price = (84+91)/2 = 87.5. "
    "xbar turns a time column into an evenly-spaced group key with no extra setup."
)

doc.save(os.path.join(os.path.dirname(__file__), "xbar_explainer.pdf"))
