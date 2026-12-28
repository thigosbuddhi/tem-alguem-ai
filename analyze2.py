"""Applies the rules in test-2.md, with the three models side by side.
Written before the two new models were asked any question of the test."""
import collections
import analyze, run2

NAMES = (run2.READER, *run2.MODELS)
KINDS = ("yes", "no", "don't know", "unclear")


def second(rows):
    """Per version, question 1: same, mismatch, can't tell. And same / all for each first word."""
    table, same = collections.defaultdict(collections.Counter), collections.Counter()
    for r in rows:
        first, said = r["first word"], r["explanation"]
        if first not in KINDS[:3] or said not in KINDS[:3]:
            table[r["version"]]["can't tell"] += 1
        else:
            table[r["version"]]["same" if first == said else "mismatch"] += 1
        same[r["version"], first, "all"] += 1
        same[r["version"], first, "same"] += first == said
    return table, same


def mostly_first_word(same, version, answer):
    return same[version, answer, "same"] * 2 < same[version, answer, "all"]


if __name__ == "__main__":
    for model in NAMES:
        rows = run2.load(run2.answers_file(model))
        n, out = analyze.read(rows)
        path = run2.HERE / f"second-count-{model.replace(':', '-')}.jsonl"
        seconds = run2.load(path)
        table, same = second(seconds)
        print(f"\n=== {model}: {len(rows)} answers, {len(seconds)} explanations read. yes / no / don't know / unclear")
        for q in run2.run.QUESTIONS:
            print(q, *(" / ".join(str(n[v, q, k]) for k in KINDS) for v in range(1, 9)), sep=" | ")
        for name, version, _, answer, _ in analyze.COMPARISONS:
            _, pairs, result = out["comparisons"][name]
            if seconds and name != "F" and result == "difference: more" and mostly_first_word(same, version, answer):
                result += ", mostly in the first word"
            print(" ", name, answer, pairs, result)
        for v in range(1, 9):
            wrong, unreliable = out["mistakes"][v]
            lies = {q: n[v, q, "yes" if ok == "no" else "no"] for q, ok in analyze.RIGHT.items()}
            print(f"  v{v} agrees {out['just agrees'][v]} mistakes {wrong} unreliable {unreliable}"
                  f" | without don't know {lies} | second count {dict(table[v])}")
