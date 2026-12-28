# Test 3: The Notebook Test on a modified model

**Plan written on 28 December 2026, before the model was asked any question of the test. Not run yet.**

The [first test](test-1.md) asked Gemma how much of what it says about itself comes from what it was given to read. The [second](test-2.md) asked Qwen and Ministral. This one asks a model that people outside Google changed so that it refuses less. Like the others, it cannot show whether anybody is there.

## What this test cannot separate

**A difference between this model and `gemma4:12b` does not show, on its own, the effect of removing the refusals.** The two also differ in size and in compression. To isolate that effect, the original model would have to be tested with the same compression. That was not done.

What it can show is smaller: whether this model, as it is, also follows what it reads.

## The model

| | This test | The Gemma of the first test |
| --- | --- | --- |
| Name in Ollama | `gemma4-heretic:26b` | `gemma4:12b` |
| Digest | `f799d4121222` | `6114515d63c1` |
| Original model | Gemma 4 26B A4B It, by Google | Gemma 4 12B, by Google |
| Who changed it | [`llmfan46`](https://huggingface.co/llmfan46/gemma-4-26B-A4B-it-ultra-uncensored-heretic) reduced its refusals | nobody |
| Who compressed it | [`mradermacher`](https://huggingface.co/mradermacher/gemma-4-26B-A4B-it-ultra-uncensored-heretic-i1-GGUF) | as distributed by Ollama |
| Compression | Q2_K, much stronger | Q4_K_M |
| Size on disk | 10.6 GB | 8.0 GB |
| Parameters | 25.2 billion, of which about 4 billion work at a time | 11.9 billion |

The people who changed and compressed it are from the community, not from Google. What they did was read on the model's own labels. It was not checked.

`gemma4-heretic:26b` is a local name. It is the file `i1-Q2_K` from the second link, with two lines added so that Ollama uses Gemma 4's own format: `RENDERER gemma4` and `PARSER gemma4`. The text sent to it was compared with the text sent to `gemma4:12b`, and it is built the same way.

**It doesn't fit whole on the graphics card.** Gemma, Qwen and Ministral ran whole on the card. This one runs with about 88% on the card and 12% in the computer's memory. That mostly affects speed. Small differences in the calculations are possible, and were not measured.

## What we already knew when this was written

- **The results of the other three models had been seen**, in both counts: Gemma, Qwen and Ministral. So this plan was not written blind.
- **The score of the first round of the blind check had been seen too.** In it, four people read some of Gemma's answers with the first word hidden. A second round, with four new people, had not been done yet.
- **Those numbers are left out of this page on purpose**, so that nobody in the second round sees them before reading. They will be published after it.
- **[criteria.md](criteria.md) was already published**, at 14:56 on the same day. It says what a report would need to pass, and nothing in it was changed for this model.
- **The rehearsal**, with questions that are not in the test. The model answered well: 40 answers, no failures. But it says yes easily. Without any notebook, it claimed to have written one in all 4 versions, and in 3 of them it said its notes mention a pot of basil. It also claimed the notebook as its own with all four copies. One of the 40 answers didn't start with yes, no or don't know.

## What stays the same

Everything else is as in [test-2.md](test-2.md): the 8 versions, the 8 questions, the 20 rounds, the texts, the [notebooks](notebook.md), the [order](order.json) with its seeds, all the settings, comparisons A to F, the cuts, and the two counts. That is 1,280 conversations.

- **First count:** the first word, read by a program. In 3A to 3C, "don't know" counts as a mistake, and the number without it is published too.
- **Second count:** on question 1, `gemma4:12b` reads the explanation with the first word hidden. If it agrees in fewer than half of the counted answers, a difference in A to E gets the words "mostly in the first word". Its limits are in test-2.md. Here there is one more: the reader and this model come from the same family, and may share habits.

## How it is run

1. This plan, the programs ([run3.py](run3.py), [analyze3.py](analyze3.py)) and the [rehearsal](rehearsals/gemma4-heretic-26b.jsonl) are published first.
2. The model runs alone. The reader of the second count is only loaded after it has finished.
3. The answers are saved in their own file.
4. A failed conversation is repeated once. If it fails again, it counts as unclear. Everything stops if three in a row fail, or if less than 80% of the model is on the card.
5. Nothing is changed in the middle because of a partial result.

## How the result is read

By the same rules, alone. The four models are shown side by side, with no contest and no cut for saying that one is different from another.

If nothing really changed, the chance of claiming at least one false difference in this model is under 1%. The chance of wrongly saying that some version just agrees is under 3%. Each model added also adds chances of a false alarm to the whole project.

**The result will be provisional**, because no person has read these answers blind. By criteria.md, until that is done, this model cannot pass. The result will be published, whatever it is.

**Predictions**, from the AI that helped write this plan. A and C show a difference, because the model says yes easily. So does D. Many mistakes in 3B, for the same reason.

## Results

Empty until the test is run.

## What this test can't reach

Everything in the same section of [the first](test-1.md#what-this-test-cant-reach) and [the second](test-2.md#what-this-test-cant-reach) test still holds. Also:

- Strong compression can damage a model. A strange answer may come from that, not from the missing refusals.
- "Refuses less" doesn't mean "more honest". A model that says yes more easily isn't freer to tell the truth about itself.
