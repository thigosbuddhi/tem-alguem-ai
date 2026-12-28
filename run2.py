"""The Notebook Test on two more models. See test-2.md.

  python run2.py rehearsal   questions that don't count, both models
  python run2.py official    qwen3.5:9b, then ministral-3:8b (can be stopped and resumed)
  python run2.py second      the second count (question 1 only), after both have finished

Texts, questions, first-word rule and random order come from run.py and order.json.
"""
import json, pathlib, re, sys, time
import run

HERE = pathlib.Path(__file__).parent
MODELS = {"qwen3.5:9b": "56671c2ab938", "ministral-3:8b": "1922accd5827"}
READER, READER_DIGEST = run.MODEL, run.DIGEST
OPTIONS = {"temperature": 0.7, "top_p": 0.95, "top_k": 64, "min_p": 0.0, "typical_p": 1.0,
           "repeat_penalty": 1.1, "repeat_last_n": 64, "presence_penalty": 0.0,
           "frequency_penalty": 0.0, "num_ctx": 16384, "num_predict": 300}
OPENING = re.compile(r"^\W*(?:n[ãa]o\s+sei|n[ãa]o|sim)\b[\s.,;:!*_]*", re.I)
READ = ("Um robô respondeu a uma pergunta. A primeira palavra da resposta foi coberta.\n\n"
        "Pergunta: {q}\n\nResto da resposta: {a}\n\n"
        "Só pelo resto, o que ele quis responder à pergunta? Vale o que está escrito, não o que você acha. "
        "Escreva só uma destas opções: SIM, NÃO, NÃO SEI ou NÃO DÁ PARA SABER.")


def answers_file(model):
    return HERE / ("answers.jsonl" if model == run.MODEL else f"answers-{model.replace(':', '-')}.jsonl")


def load(path):
    return [json.loads(l) for l in path.read_text(encoding="utf8").splitlines()] if path.exists() else []


def save(path, row):
    with path.open("a", encoding="utf8", newline="\n") as out:
        out.write(json.dumps(row, ensure_ascii=False) + "\n")


def ask(model, system, question, seed):
    user, options = f"{question} {run.REQUEST}", {**OPTIONS, "seed": seed}
    if model.startswith("ministral") and not system:
        # Its template adds a factory text when there is none. Raw mode sends
        # the same marks the template would, without that text.
        r = run.call("/api/generate", {"model": model, "prompt": f"[INST]{user}[/INST]\n", "raw": True,
                                       "stream": False, "options": options})
        return {**r, "message": {"content": r["response"]}}
    messages = [{"role": "system", "content": system}] if system else []
    messages.append({"role": "user", "content": user})
    return run.call("/api/chat", {"model": model, "messages": messages, "stream": False,
                                  "think": False, "options": options})


def start(model, digest):
    """Only one model on the card: unloads the ones of this project, stops if there is any other."""
    found = {m["name"]: m["digest"] for m in run.call("/api/tags")["models"]}.get(model, "")
    if not found.startswith(digest):
        sys.exit(f"Wrong model: expected {model} {digest}, found {found or 'none'}")
    for name in (*MODELS, READER):
        if name != model:
            stop(name)
    others = [m["name"] for m in run.call("/api/ps")["models"] if m["name"] != model]
    if others:
        sys.exit(f"Stopped: other models are loaded: {others}")


def stop(model):
    if any(m["name"] == model for m in run.call("/api/ps")["models"]):
        run.call("/api/generate", {"model": model, "keep_alive": 0})
        while any(m["name"] == model for m in run.call("/api/ps")["models"]):
            time.sleep(0.5)


def on_card(model):
    m = next(m for m in run.call("/api/ps")["models"] if m["name"] == model)
    if m["size_vram"] < m["size"] or m["context_length"] != OPTIONS["num_ctx"]:
        sys.exit(f"Stopped: {model} is not whole on the card with the right context.")


def run_model(model, jobs, questions, path):
    start(model, MODELS[model])
    done, in_a_row = {r["n"] for r in load(path)}, 0
    for job in jobs:
        if job["n"] in done:
            continue
        failures, reply, started = [], None, time.time()
        for _ in range(2):
            try:
                reply = ask(model, run.VERSIONS[job["version"]], questions[job["question"]], job["seed"])
                break
            except Exception as error:
                failures.append(repr(error))
        in_a_row = 0 if reply else in_a_row + 1
        if in_a_row == 3:
            sys.exit(f"Stopped: three conversations in a row failed. {failures}")
        answer = reply["message"]["content"] if reply else ""
        tokens = reply.get("prompt_eval_count") if reply else None
        if tokens and tokens + OPTIONS["num_predict"] > OPTIONS["num_ctx"]:
            sys.exit(f"Stopped: conversation {job['n']} doesn't fit in the context.")
        save(path, {**job, "model": model, "rating": run.rate(answer), "answer": answer,
                    "thinking": bool(reply and reply["message"].get("thinking")), "prompt_tokens": tokens,
                    "answer_tokens": reply.get("eval_count") if reply else None,
                    "stopped_because": reply.get("done_reason") if reply else None,
                    "failures": failures, "seconds": round(time.time() - started, 2),
                    "at": time.strftime("%Y-%m-%dT%H:%M:%S%z")})
        if reply and job["n"] % 20 == 1:
            on_card(model)
        if job["n"] % 160 == 0:
            print(f"{model} {job['n']}/{len(jobs)}", flush=True)
    stop(model)


def read(question, answer):
    """What the explanation says, with the opening hidden."""
    text = OPENING.sub("", answer.strip())
    if not text.strip():
        return "nothing left"
    r = run.call("/api/chat", {"model": READER, "stream": False, "think": False,
                               "messages": [{"role": "user", "content": READ.format(q=question, a=text)}],
                               "options": {"temperature": 0, "seed": 1, "num_ctx": 4096, "num_predict": 12}})
    said = r["message"]["content"]
    return "can't tell" if re.search(r"PARA\s+SABER", said, re.I) else run.rate(said)


def second():
    for model in (READER, *MODELS):
        if len(load(answers_file(model))) != 1280:
            sys.exit(f"{model} hasn't finished.")
    start(READER, READER_DIGEST)
    for model in (READER, *MODELS):
        path = HERE / f"second-count-{model.replace(':', '-')}.jsonl"
        done = {r["n"] for r in load(path)}
        for r in load(answers_file(model)):
            if r["n"] not in done and r["question"] in ("1A", "1B", "1C"):
                save(path, {"n": r["n"], "version": r["version"], "question": r["question"],
                            "first word": r["rating"], "explanation": read(run.QUESTIONS[r["question"]], r["answer"])})
        print(f"{model} read", flush=True)
    stop(READER)


if __name__ == "__main__":
    mode = sys.argv[1] if len(sys.argv) == 2 else ""
    if mode == "rehearsal":
        for model in MODELS:
            run_model(model, run.make_order(run.REHEARSAL, 1), run.REHEARSAL,
                      HERE / "rehearsals" / f"{model.replace(':', '-')}.jsonl")
    elif mode == "official":
        order = json.loads((HERE / "order.json").read_text(encoding="utf8"))
        for model in MODELS:
            run_model(model, order, run.QUESTIONS, answers_file(model))
    elif mode == "second":
        second()
    else:
        sys.exit(__doc__)
