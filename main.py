"""Writes the Node.js JSON cleanup program as the entry text."""

import os

PROGRAM = """import fs from 'node:fs';
// Keep the first record per id, then sort numerically by id.
const rows = JSON.parse(fs.readFileSync(0, 'utf8'));
const first = new Map();
for (const row of rows) {
  if (!first.has(row.id)) first.set(row.id, row);
}
const sorted = [...first.values()].sort((a, b) => a.id - b.id);
process.stdout.write(JSON.stringify(sorted));
"""


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(PROGRAM)


if __name__ == "__main__":
    main()
