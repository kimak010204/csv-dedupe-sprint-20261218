"""Write the Node CSV-dedupe program that is judged as the entry text."""

import os
from pathlib import Path

PROGRAM = """import { readdirSync, readFileSync, writeFileSync, mkdirSync } from 'node:fs';

// Header verbatim once, kept out of the set so a data row equal to it
// survives; then the first copy of each whole row, in original order.
mkdirSync('/output', { recursive: true });
for (const name of readdirSync('/input')) {
  if (!name.endsWith('.in')) continue;
  const body = readFileSync('/input/' + name, 'utf8');
  const lines = body === '' ? [] : body.split('\\n');
  if (lines.at(-1) === '') lines.pop(); // ignore one trailing empty line
  const seen = new Set(), kept = lines.slice(0, 1);
  for (let i = 1; i < lines.length; i++) {
    const before = seen.size;
    seen.add(lines[i]); // one lookup: size grows only for a new row
    if (seen.size > before) kept.push(lines[i]);
  }
  writeFileSync('/output/' + name.slice(0, -3) + '.out',
    kept.length ? kept.join('\\n') + '\\n' : '');
}
"""


def main() -> None:
    folder = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "entry.txt").write_text(PROGRAM, encoding="utf-8", newline="\n")


if __name__ == "__main__":
    main()
