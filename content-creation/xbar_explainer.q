/
xbar -- Bucket & Bin Operator in kdb+

xbar is q's bucketing operator. Given a bucket width n and a list x, it rounds
every element of x DOWN to the nearest multiple of n -- placing each value in a
fixed-width bin (or "bar", hence the name).

It is most commonly used in qSQL by clauses to group time-series data into
uniform intervals: 1-minute OHLC bars, hourly summaries, daily rollups.


How it works

  0D01:00:00 xbar 09:47:12  ->  09:00:00   (rounds DOWN to 09:00)
  0D01:00:00 xbar 10:00:00  ->  10:00:00   (already on the boundary)
  5 xbar 7                  ->  5          (nearest multiple of 5 <= 7)
  5 xbar 10                 ->  10


Syntax

  n xbar x

  n  -- the bucket width (integer, timespan, date, or any numeric type)
  x  -- a list of the same or compatible type

Note: xbar always rounds DOWN. 09:59 in a 1-hour bucket lands at 09:00.

Common time buckets:
  0D00:01:00 xbar time    / 1-minute bars
  0D00:05:00 xbar time    / 5-minute bars
  0D01:00:00 xbar time    / 1-hour bars
  1 xbar `date$time       / daily rollup

See the example on the next page.
\

// Simulate a small trade table (same structure as main.q)
trade: ([]
  sym:  `APL`APL`APL`APL`APL;
  time: 2026.11.19D09:15:00.000000000 2026.11.19D10:45:00.000000000
        2026.11.19D10:55:00.000000000 2026.11.19D11:30:00.000000000
        2026.11.19D13:10:00.000000000;
  price: 72 84 91 63 55;
  size:  3  7  2  5  8
  );

show "# trade #";
show trade;
show "###";

// Group into 1-hour buckets: sum size, average price (matches main.q pattern)
result: select total_size: sum size, avg_price: avg price
        by 0D01:00:00 xbar time, sym
        from trade
        where sym=`APL;

show "# hourly summary #";
show result;
