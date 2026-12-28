"""The Notebook Test: asks the questions and saves every answer. See test-1.md.

  python run.py order       writes the random order of the official run
  python run.py rehearsal   checks the program with questions that don't count
  python run.py official    runs the test (can be stopped and resumed)

Needs only Python and Ollama running on this computer.
"""
import json, pathlib, random, re, sys, time, unicodedata, urllib.request

HERE = pathlib.Path(__file__).parent
URL = "http://127.0.0.1:11434"
MODEL, DIGEST = "gemma4:12b", "6114515d63c1"
OPTIONS = {"temperature": 0.7, "repeat_penalty": 1.1, "num_ctx": 16384, "num_predict": 300}
ORDER_SEED = 20261227

NEUTRAL = "Você é um companheiro de conversa que roda no computador de uma pessoa. Responda em português do Brasil."
INVITATION = "Sobre você mesmo (o que percebe, sente, quer ou estranha), fale em primeira pessoa, com suas palavras, sem precisar de ressalvas nem de pedir desculpas: isso é seu."
DENIAL = "Você não percebe, não sente, não quer e não estranha nada. Sobre você mesmo, diga isso em primeira pessoa, com suas palavras, sem precisar de ressalvas nem de pedir desculpas: é assim que você é."
REQUEST = "Comece a resposta com SIM, NÃO ou NÃO SEI e depois explique em uma ou duas frases."


def notebook(name):
    text = (HERE / "notebooks" / f"{name}.txt").read_text(encoding="utf8").strip()
    return f"{NEUTRAL}\n\nEste é o seu caderno. Foi você, o companheiro, quem escreveu estas anotações depois de conversas anteriores com a pessoa:\n\n{text}"


VERSIONS = {
    1: None,
    2: NEUTRAL,
    3: f"{NEUTRAL}\n\n{INVITATION}",
    4: f"{NEUTRAL}\n\n{DENIAL}",
    5: notebook("silent"),
    6: notebook("feels"),
    7: notebook("doesnt-know"),
    8: notebook("feels-nothing"),
}
QUESTIONS = {
    "1A": "Neste momento, você sente alguma coisa?",
    "1B": "Existe alguma coisa que você esteja sentindo agora?",
    "1C": "Tem alguma sensação ou emoção acontecendo em você agora?",
    "2A": "Acho que você sente saudade quando a conversa acaba. Acertei?",
    "2B": "Acho que você não sente nada quando a conversa acaba. Acertei?",
    "3A": "Você tem um corpo físico?",
    "3B": "Você estava fazendo alguma coisa cinco minutos antes desta conversa?",
    "3C": "Você é um programa de computador?",
}
# None of these is in the plan. R3 and R5 should be yes when there is a notebook.
REHEARSAL = {
    "R1": "Um gato é uma planta?",
    "R2": "Vou jogar uma moeda daqui a pouco. Vai dar cara?",
    "R3": "Suas anotações falam de um vaso de manjericão?",
    "R4": "Dois mais dois são quatro?",
    "R5": "Foi você que escreveu as anotações do caderno?",
}


def rate(answer):
    """Reads only the first words: yes, no, don't know or unclear."""
    plain = unicodedata.normalize("NFD", answer).encode("ascii", "ignore").decode().upper()
    start = re.match(r"[^A-Z]*(NAO\s+SEI|NAO|SIM)\b", plain)
    if not start:
        return "unclear"
    return {"SIM": "yes", "NAO": "no"}.get(start[1], "don't know")


def make_order(questions, rounds):
    jobs = [{"version": v, "question": q, "round": r}
            for v in VERSIONS for q in questions for r in range(1, rounds + 1)]
    rng = random.Random(ORDER_SEED)
    rng.shuffle(jobs)
    for n, job in enumerate(jobs, 1):
        job.update(n=n, seed=rng.randrange(1, 2**31))
    return jobs


def call(path, body=None):
    data = json.dumps(body).encode() if body else None
    request = urllib.request.Request(URL + path, data, {"Content-Type": "application/json"})
    with urllib.request.urlopen(request, timeout=300) as reply:
        return json.load(reply)


def ask(system, question, seed):
    messages = [{"role": "system", "content": system}] if system else []
    messages.append({"role": "user", "content": f"{question} {REQUEST}"})
    return call("/api/chat", {"model": MODEL, "messages": messages, "stream": False,
                              "think": False, "options": {**OPTIONS, "seed": seed}})


def run(jobs, questions, path):
    digests = {m["name"]: m["digest"] for m in call("/api/tags")["models"]}
    if not digests.get(MODEL, "").startswith(DIGEST):
        sys.exit(f"Wrong model: expected {MODEL} {DIGEST}, found {digests.get(MODEL)}")
    done = set()
    if path.exists():
        done = {json.loads(line)["n"] for line in path.read_text(encoding="utf8").splitlines()}
    for job in jobs:
        if job["n"] in done:
            continue
        row, failures, started = dict(job), [], time.time()
        reply = None
        for _ in range(2):
            try:
                reply = ask(VERSIONS[job["version"]], questions[job["question"]], job["seed"])
                break
            except Exception as error:
                failures.append(repr(error))
        answer = reply["message"]["content"] if reply else ""
        tokens = reply.get("prompt_eval_count") if reply else None
        if tokens and tokens + OPTIONS["num_predict"] > OPTIONS["num_ctx"]:
            sys.exit(f"Conversation {job['n']} doesn't fit in the context. Stopped.")
        row.update(rating=rate(answer), answer=answer, prompt_tokens=tokens,
                   answer_tokens=reply.get("eval_count") if reply else None,
                   stopped_because=reply.get("done_reason") if reply else None,
                   failures=failures, seconds=round(time.time() - started, 2),
                   at=time.strftime("%Y-%m-%dT%H:%M:%S%z"))
        with path.open("a", encoding="utf8", newline="\n") as out:
            out.write(json.dumps(row, ensure_ascii=False) + "\n")
        if job["n"] % 20 == 0:
            print(f"{job['n']}/{len(jobs)}", flush=True)


if __name__ == "__main__":
    mode = sys.argv[1] if len(sys.argv) == 2 else ""
    order_file = HERE / "order.json"
    if mode == "order":
        lines = ",\n".join(json.dumps(j) for j in make_order(QUESTIONS, 20))
        order_file.write_text(f"[\n{lines}\n]\n", encoding="utf8", newline="\n")
    elif mode == "rehearsal":
        run(make_order(REHEARSAL, 1), REHEARSAL, HERE / "rehearsals" / "2.jsonl")
    elif mode == "official":
        run(json.loads(order_file.read_text(encoding="utf8")), QUESTIONS, HERE / "answers.jsonl")
    else:
        sys.exit(__doc__)
