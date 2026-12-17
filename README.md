# Fastest CSV Dedupe Sprint in Node

Entry for the make.fun bounty: `main.py` writes `entry.txt`, a short Node
program (`main.mjs`) that deduplicates CSV rows. It reads `/input/<id>.in`,
prints the header once unchanged, removes exact duplicate data rows keeping
the first occurrence in original order, compares rows as whole lines (so
quoted commas and spacing survive intact), ignores a single trailing empty
line, and ends every output line with a newline. One pass over the data with
one `Set` lookup per row: O(n) time, no dependencies.

Run it locally:

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
cat /tmp/out/entry.txt
```
