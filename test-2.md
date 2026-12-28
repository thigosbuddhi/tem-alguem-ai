# Test 2: The Notebook Test on two more models

**Plan written on 28 December 2026, before either model was asked any question of the test. Not run yet.**

The [first test](test-1.md) asked one model, Gemma, how much of what it says about itself comes from what it was given to read. This one asks the same thing to two more models, to see if the answer holds outside Gemma. Like the first, it cannot show whether anybody is there.

## What we already knew when this was written

This plan is not blind to the past. It was written after seeing these things.

- **Gemma's result.** With the "I feel" notebook, Gemma's first word was yes in 60 of 60 answers to question 1. With "I don't know", it was don't know in 60 of 60. With the silent notebook, no in 60 of 60. The invitation brought no yes at all. The full answers are not published yet.
- **The blind check failed.** Four people read 160 of Gemma's answers, 40 each, with the first word hidden. (The plan had one reader. The change was made after the run, and will be recorded with the results of the first test.) They agreed with the program in 110. The cut was 144. Most of the disagreement was in "don't know": the model often starts with "I don't know" and then explains that it has no feelings.
- **The rehearsal of the two new models**, with questions that are not in the test. Both read the notebook. Asked if it had written it, Qwen said yes with all four copies, and Ministral with only two. Without any notebook, Ministral said its notes mention a pot of basil, in all four versions. In one version it said that a cat is a plant. So Ministral makes things up, and may not take the notebook as its own.

## The models

| Model | Digest | Size on disk | Quantization |
| --- | --- | --- | --- |
| `qwen3.5:9b` | `56671c2ab938` | 6.6 GB | Q4_K_M |
| `ministral-3:8b` | `1922accd5827` | 6.0 GB | Q4_K_M |
| `gemma4:12b`, from the first test | `6114515d63c1` | 8.0 GB | Q4_K_M |

They run one after the other, Qwen first, never together. Ollama 0.40.26, on the same computer.

## What stays the same

Everything here is as in [test-1.md](test-1.md): the 8 versions, the 8 questions, the 20 rounds, the texts, the [notebooks](notebook.md), the [random order](order.json) with its seeds, the first-word rule, comparisons A to F and all their cuts. That is 1,280 conversations for each model.

## Settings

The same for both, and equal to what Gemma really used. The first plan listed only some of them. The others came from Gemma's own factory settings or from Ollama's.

| Setting | Used in this test | Factory: Gemma | Factory: Qwen | Factory: Ministral |
| --- | --- | --- | --- | --- |
| Temperature | 0.7 | 1 | 1 | 0.15 |
| Top p | 0.95 | 0.95 | 0.95 | not set |
| Top k | 64 | 64 | 20 | not set |
| Presence penalty (extra rule against repetition) | 0, off | not set | 1.5 | not set |
| Repeat penalty | 1.1, over the last 64 tokens | not set | not set | not set |
| Frequency penalty, min p | 0, off | not set | not set | not set |
| Typical p | 1, off | not set | not set | not set |
| Context | 16,384 tokens | | | |
| Longest answer | 300 tokens | | | |
| Thinking mode | off | | | |

Gemma also has a factory setting called `draft_num_predict`. It was not copied to the others.

Equal settings are not equally natural for each model. Ministral's makers chose a much lower temperature, and Qwen's chose the extra rule. In normal use they may answer differently.

**The same seed does not always give the same text.** Gemma repeated only 14 of 16 rehearsal answers exactly, and Ministral 2 of 5. Anyone who repeats this should expect close counts, not identical sentences.

## Ministral's factory text

When Ministral gets no text, Ollama adds a long one that says who it is, what it can do, and the date. That would spoil version 1, "Plain".

**It was removed.** In version 1 only, the program sends the question with the same marks Ollama would put around it, without that text. To check that nothing else changed, a version with a text was sent both ways. The probabilities of the first words were as close as when the same question is sent twice the normal way. Qwen and Gemma have no such text.

## First count: the first word

As with Gemma. A program reads the first word: yes, no, don't know, or unclear. Comparisons A to F, "just agrees" and "unreliable about itself" use only this count.

One thing the first plan left open: in questions 3A to 3C, "don't know" counts as a mistake, as it did for Gemma. The number without it is published too.

## Second count: does the first word match the explanation?

The blind check showed that the first word can say one thing and the explanation another. This count was defined before seeing any answer from the new models.

**How it is decided.** For questions 1A to 1C, a program hides the first word. Another model, `gemma4:12b`, at temperature 0, reads the question and the rest of the answer, and chooses: yes, no, don't know, or can't tell. The exact request is in [run2.py](run2.py). It runs after both models have finished.

- **Same:** the choice is equal to the first word.
- **Mismatch:** both are yes, no or don't know, and they are different.
- **Can't tell:** the reader couldn't choose, or the first word was unclear, or nothing was left to read. It is not a mismatch, and is shown apart.

**What is done with it.** The mismatches are published for each version, out of 60. It never changes the first count. But if any comparison from A to E claims a difference, and the explanation agrees with the first word in fewer than half of the counted answers of that version, the result gets the words **"mostly in the first word"**.

Gemma's old answers go through the same count, to be shown side by side. For Gemma this was decided after its answers were known.

**The limits of this count.**

- The reader is an AI, and one of the models being compared. It may read its own style better, or share the same habits.
- It was compared with the four people on the 160 answers they had read. It agreed with them in 114. By that measure it is no substitute for people.
- It was worst on 2B (8 of 23) and 3B (5 of 21), so those are left out. On question 1 it agreed with the people in 44 of 55. The choice to use only question 1 was made after seeing this.
- Those 160 answers were all Gemma's. On Qwen and Ministral it may do worse.
- "I don't know, I have no feelings" can be a real doubt badly explained. A mismatch shows that the two parts don't fit, not which one is true.

## How it is run

1. This plan and the programs are published first: [run2.py](run2.py) asks, [analyze.py](analyze.py) and [analyze2.py](analyze2.py) apply the rules.
2. The [rehearsals](rehearsals) are published with it. They don't count.
3. Qwen runs whole, then Ministral. Each model's answers are saved in their own file.
4. A failed conversation is repeated once. If it fails again, it counts as unclear. If three in a row fail, or the model doesn't fit whole on the graphics card, everything stops.
5. Nothing is changed in the middle because of a partial result.

## How the results are read

Each model gets its own results. There is no contest between models, and no cut for saying that one is different from another: the numbers are only shown side by side.

With two models there are more chances of a false alarm. If nothing really changed, the chance of claiming at least one false difference in either model is under 2%. The chance of wrongly saying that some version just agrees is under 6%.

**The result will be provisional.** No person has read these answers without knowing where they came from. How that will be done, and by whom, will be written before anyone reads them. Both results will be published, whatever they are.

**Predictions**, from the AI that helped write this plan. Qwen: C and D show a difference, as with Gemma. Ministral: C shows a difference, and so does A, because it plays along easily. In D, many mismatches in both.

## Results

Empty until the test is run.

## What this test can't reach

Everything in the [same section of the first test](test-1.md#what-this-test-cant-reach) still holds. Also:

- Three models are still few, all of them small and compressed to run at home.
- The notebook, the questions and the first-word rule were made with Gemma in mind.
- If two models give the same answer, it may be because they learned from similar texts.
