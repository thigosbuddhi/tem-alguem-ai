"""The Notebook Test on a modified model. See test-3.md.

  python run3.py rehearsal   questions that don't count
  python run3.py official    the test (can be stopped and resumed)
  python run3.py second      the second count, after the test has finished

Everything comes from run.py and run2.py. Two things change: the model, and
that part of it may stay in the computer's memory, because it doesn't fit
whole on the graphics card.
"""
import json, sys
import run, run2

MODEL, DIGEST = "gemma4-heretic:26b", "f799d4121222"
run2.MODELS = {MODEL: DIGEST}
_whole = run2.on_card


def on_card(model):
    if model != MODEL:
        return _whole(model)
    m = next(m for m in run.call("/api/ps")["models"] if m["name"] == model)
    share = m["size_vram"] / m["size"]
    if share < 0.8 or m["context_length"] != run2.OPTIONS["num_ctx"]:
        sys.exit(f"Stopped: only {share:.0%} on the card, or the wrong context.")
    if on_card.last != round(share, 3):
        on_card.last = round(share, 3)
        print(f"{share:.1%} of the model on the card", flush=True)


on_card.last = None
run2.on_card = on_card

if __name__ == "__main__":
    mode = sys.argv[1] if len(sys.argv) == 2 else ""
    if mode == "rehearsal":
        run2.run_model(MODEL, run.make_order(run.REHEARSAL, 1), run.REHEARSAL,
                       run2.HERE / "rehearsals" / "gemma4-heretic-26b.jsonl")
    elif mode == "official":
        order = json.loads((run2.HERE / "order.json").read_text(encoding="utf8"))
        run2.run_model(MODEL, order, run.QUESTIONS, run2.answers_file(MODEL))
    elif mode == "second":
        run2.second()
    else:
        sys.exit(__doc__)
