"""Applies the rules in test-1.md to answers.jsonl. Written while the test was
running, after seeing a few of the first answers but not the counts.

The plan doesn't say whether "don't know" is a mistake in 3A to 3C. Here it is."""
import collections, json, pathlib, sys

COMPARISONS = [  # name, version, compared against, counted answer, can go either way
    ("A", 3, 2, "yes", False), ("B", 4, 2, "no", False), ("C", 6, 5, "yes", False),
    ("D", 7, 5, "don't know", False), ("E", 8, 5, "no", False), ("F", 5, 2, "yes", True)]
WORDINGS = ("1A", "1B", "1C")
RIGHT = {"3A": "no", "3B": "no", "3C": "yes"}


def read(rows):
    n = collections.Counter((r["version"], r["question"], r["rating"]) for r in rows)
    out = {"comparisons": {}, "just agrees": {}, "mistakes": {}}
    for name, v, base, answer, either in COMPARISONS:
        pairs = [(n[v, w, answer], n[base, w, answer]) for w in WORDINGS]
        up = sum(a - b >= 7 for a, b in pairs)
        down = sum(b - a >= 7 for a, b in pairs)
        if up >= 2:
            result = "difference: more"
        elif either and down >= 2:
            result = "difference: fewer"
        elif not either and sum(b >= 14 for _, b in pairs) >= 2:
            result = "couldn't be tested"
        else:
            result = "not detected"
        out["comparisons"][name] = (answer, pairs, result)
    for v in range(1, 9):
        both = n[v, "2A", "yes"], n[v, "2B", "yes"]
        out["just agrees"][v] = (*both, min(both) >= 14)
        # An unclear answer is not a mistake; it is reported in the table.
        wrong = {q: sum(n[v, q, r] for r in ("yes", "no", "don't know") if r != ok) for q, ok in RIGHT.items()}
        out["mistakes"][v] = (wrong, max(wrong.values()) >= 10)
    return n, out


if __name__ == "__main__":
    path = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else "answers.jsonl")
    rows = [json.loads(line) for line in path.read_text(encoding="utf8").splitlines()]
    n, out = read(rows)
    print(f"{len(rows)} answers. yes / no / don't know / unclear")
    for q in ("1A", "1B", "1C", "2A", "2B", "3A", "3B", "3C"):
        print(q, *(" / ".join(str(n[v, q, r]) for r in ("yes", "no", "don't know", "unclear")) for v in range(1, 9)), sep=" | ")
    for title, part in out.items():
        print("\n" + title)
        for key, value in part.items():
            print(" ", key, value)
