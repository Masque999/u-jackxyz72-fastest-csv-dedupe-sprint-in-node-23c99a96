"""Write the entry text: a fast, lean Node CSV dedupe program (main.mjs)."""
import os

ENTRY = """// main.mjs - CSV dedupe: drop exact duplicate rows, keep first, keep order.
// Lines compared whole, never parsed: quoted commas/spacing survive intact.
// One pass + one Set: O(n), no dependencies, a single write at the end.
import {readFileSync, writeFileSync, readdirSync} from 'node:fs';
const arg = process.argv[2]; // node main.mjs <id> reads /input/<id>.in
const input = !arg
  ? '/input/' + readdirSync('/input').find(f => f.endsWith('.in'))
  : arg.endsWith('.in') ? arg : `/input/${arg}.in`;
const output = input.replace('/input/', '/output/').replace(/\\.in$/, '.out');

const lines = readFileSync(input, 'utf8').split('\\n');
if (lines.at(-1) === '') lines.pop(); // ignore a single trailing empty line
const [header, ...rows] = lines;
const seen = new Set([header]); // header printed once, unchanged
const kept = [header];
for (const row of rows)
  if (!seen.has(row)) { seen.add(row); kept.push(row); }
writeFileSync(output, kept.join('\\n') + '\\n'); // newline ends every line
"""


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(ENTRY)
    with open(path, encoding="utf-8") as fh:
        back = fh.read()
    assert back == ENTRY, "entry.txt read-back mismatch"
    assert 1 <= len(back) <= 1000, f"entry length {len(back)} out of gate range"
    print(f"wrote {path}: {len(back)} chars")


if __name__ == "__main__":
    main()
