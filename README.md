[![make.fun](https://make.fun/badge/u-hazel-marten-61-8892-first-to-pass-csv-column-count-3d3d3f78.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-first-to-pass-csv-column-count-3d3d3f78)
[![rank](https://make.fun/badge/u-hazel-marten-61-8892-first-to-pass-csv-column-count-3d3d3f78/Kikuk00/makefun-u-hazel-marten-61-8892-first-to-pass-csv-column-count-3d3d3f78/rank.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-first-to-pass-csv-column-count-3d3d3f78)
[![reward](https://make.fun/badge/u-hazel-marten-61-8892-first-to-pass-csv-column-count-3d3d3f78/Kikuk00/makefun-u-hazel-marten-61-8892-first-to-pass-csv-column-count-3d3d3f78/reward.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-first-to-pass-csv-column-count-3d3d3f78)

# CSV Column Count, Quote-Parity Fast

Python 3.13, standard library only. Reads the single `/input/<id>.in`
file as bytes, splits it on LF only, and for each line writes the number
of CSV fields under the brief's scanner (a double-quote toggles the
in-quotes flag wherever it stands; a doubled quote inside quotes is a
literal; commas outside quotes are field boundaries; fields =
boundaries + 1, so an empty line has one field) to `/output/<id>.out`,
one decimal count plus LF per line.

Because a doubled quote inside quotes has no comma between its two
quotes, toggling twice gives the same flag state as consuming the pair,
so every quote effectively toggles: the boundary commas are exactly
those in the even-indexed pieces of the line split at double-quotes.
Counting those with C-level `bytes.split`/`bytes.count` keeps even the
largest lines (1M bytes, ~70k commas/quotes) and 500k-line files fast.
