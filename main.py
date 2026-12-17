"""Write the CSV deduplication entry program to /output/entry.txt."""

import os

ENTRY = """// main.mjs - one pass, one Set lookup per row.
import {mkdirSync, readFileSync, readdirSync, writeFileSync} from 'node:fs';
import {dirname, join} from 'node:path';
const input = process.argv[2] ??
  join('/input', readdirSync('/input').find(f => f.endsWith('.in')));
const output = process.argv[3] ??
  input.replace(/\\.in$/, '.out').replace('/input/', '/output/');
let text = readFileSync(input, 'utf8');
if (text.includes('\\r\\n')) text = text.replaceAll('\\r\\n', '\\n');
const lines = text.split('\\n');
if (lines.at(-1) === '') lines.pop(); // one trailing empty line ignored
mkdirSync(dirname(output), {recursive: true});
if (!lines.length) writeFileSync(output, '');
else {
  const seen = new Set(), out = [lines[0]]; // header once, unchanged
  for (let i = 1; i < lines.length; i++) {
    const line = lines[i], size = seen.size;
    seen.add(line); // whole-line key
    if (seen.size !== size) out.push(line); // first occurrence
  }
  writeFileSync(output, out.join('\\n') + '\\n');
}
"""


def main() -> None:
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
