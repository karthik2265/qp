import sys
import os
sys.path.insert(0, os.path.dirname(__file__))
from pdf_utils import KDBPdf

doc = KDBPdf("kdb+/q  |  Find Mismatched Segments")

doc.section("Problem")
doc.body(
    'Given two equal-length strings, return every consecutive run of positions\n'
    'where they differ -- each run as a pair of substrings.'
)
doc.divider()

doc.section("Solution  --  q code")
doc.highlighted_code_block([
    'x: "earth";  y: "empty"',
    "/ step 1: compare every position at once -- returns a boolean vector",
    "c:    x = y;                        / 1 0 0 1 0b",
    "/ step 2: pull out indices where strings differ",
    "idxes: where c=0;                   / 1 2 4",
    "/ step 3: fold over indices, grouping consecutive ones into sublists",
    "getCuts: {[res;idx]",
    "  if[0=count res; res ,: enlist enlist idx; :res];  / seed the first group",
    "  l: last res;                                      / grab the open group",
    "  if[0=count l; l ,: idx; res[(count res)-1]:l; :res];  / fill if empty",
    "  prevIdx: last l;",
    "  if[1=idx-prevIdx; l ,: idx; res[(count res)-1]:l; :res];  / consecutive",
    "  res ,: enlist enlist idx;         / gap detected -- open a new group",
    "  res}",
    "cuts: (enlist ()) getCuts/ idxes;   / (1 2; ,4)",
    "/ step 4: for each group of indices, slice both strings",
    'ans:  {[c] (x[c];y[c])} each cuts; / ("ar";"mp")  ("h";"y")',
])

doc.note_box(['q: same logic as Python -- without the loops, boilerplate, or 30 lines.'])

doc.save(os.path.join(os.path.dirname(__file__), "mismatched_segments.pdf"))
