import os

# The entry is the Node program below (under 1000 characters), handed
# to the judge as text.
# It reads the one CSV in /input, keeps the first occurrence of every
# whole line (header included, so it prints once), drops exact later
# duplicates, ignores a single trailing empty line, and writes the
# result to the matching .out file with a newline on every line.
PROGRAM = """// CSV dedupe: first occurrence of each whole line wins.
import { readFileSync, writeFileSync, readdirSync } from 'node:fs';

const name = readdirSync('/input')[0];
const lines = readFileSync('/input/' + name, 'utf8').split('\\n');
if (lines.at(-1) === '') lines.pop(); // one trailing empty line

const seen = new Set();
const kept = [];
for (const line of lines) {
  if (!seen.has(line)) {
    seen.add(line);
    kept.push(line);
  }
}
writeFileSync('/output/' + name.replace(/\\.in$/, '.out'), kept.join('\\n') + '\\n');
"""


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(PROGRAM)


if __name__ == "__main__":
    main()
