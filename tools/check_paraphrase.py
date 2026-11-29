"""Flag long verbatim runs between the reference summaries and the text of the standards they summarise.

The standards are copyrighted by their publishers and are NOT in this repository. To use this check, extract the text of the standards you are
summarising into a folder on your own machine (one .txt file per standard) and point this script at it. Do not commit that folder.

    python tools/check_paraphrase.py <folder-with-source-text> [--n 12] [--refs skills/health-actuarial-review/references]

A "run" is a stretch of at least N consecutive words (default 12) that appears in both a reference and a source text, ignoring case and
punctuation. Definitions and short defined terms often match for a few words, which is fine. Long runs should be reworded in your own words.
Exit code is 1 if any run of N or more words is found, so it can be used in a pre-merge check.
"""
import argparse
import re
import sys
from pathlib import Path

PAGE_MARKER = re.compile(r"^(=== PAGE \d+ ===|ASOP No\.? ?\d+.*|Doc\. No\. ?\d+.*|\d+)$", re.I)


def words(text: str) -> list[str]:
    cleaned = "\n".join(line for line in text.splitlines() if not PAGE_MARKER.match(line.strip()))
    cleaned = cleaned.lower().replace("’", "'").replace("-\n", "")
    return re.findall(r"[a-z0-9]+(?:'[a-z]+)?", cleaned)


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("source_dir")
    ap.add_argument("--n", type=int, default=12, help="minimum run length in words")
    ap.add_argument("--refs", default=str(Path(__file__).resolve().parent.parent / "skills" / "health-actuarial-review" / "references"))
    args = ap.parse_args()
    n = args.n

    grams: dict[tuple, str] = {}
    sources = sorted(Path(args.source_dir).glob("*.txt"))
    if not sources:
        print("no .txt source files found in", args.source_dir)
        return 2
    for src in sources:
        w = words(src.read_text(encoding="utf-8", errors="ignore"))
        for i in range(len(w) - n + 1):
            grams.setdefault(tuple(w[i:i + n]), src.name)

    found = False
    for ref in sorted(Path(args.refs).glob("*.md")):
        w = words(ref.read_text(encoding="utf-8"))
        hit = [False] * len(w)
        owner = {}
        for i in range(len(w) - n + 1):
            g = tuple(w[i:i + n])
            if g in grams:
                for j in range(i, i + n):
                    hit[j] = True
                owner[i] = grams[g]
        runs, i = [], 0
        while i < len(w):
            if hit[i]:
                j = i
                while j < len(w) and hit[j]:
                    j += 1
                src = next((owner[k] for k in range(i, j) if k in owner), "?")
                runs.append((j - i, " ".join(w[i:j]), src))
                i = j
            else:
                i += 1
        covered = sum(r[0] for r in runs)
        print(f"{ref.name}: {len(runs)} run(s) of {n}+ words, {covered} of {len(w)} words ({100 * covered / max(len(w), 1):.1f}%)")
        for length, text, src in sorted(runs, reverse=True)[:5]:
            found = True
            print(f"    {length} words, matches {src}: \"{text[:140]}{'...' if len(text) > 140 else ''}\"")
    return 1 if found else 0


if __name__ == "__main__":
    sys.exit(main())
