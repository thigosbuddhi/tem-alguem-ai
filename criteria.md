# What would count as proof, and what only maps a limit

**Written on 28 December 2026, finished at 14:22 (UTC-3). Published on 28 December 2026 at 14:56 (UTC-3).**

No result of these tests can prove or rule out consciousness. What they can judge is smaller: whether what a model says about itself holds up. The project tries to show that it does and, if it can't, maps where it fails.

With the rules we have today, the tests can show that a report does **not** hold up. That a report is stable, they can only suggest, never prove.

This page adds to [test-1.md](test-1.md) and [test-2.md](test-2.md). It changes neither. **If it conflicts with test-2.md, test-2.md wins**, because it was published before its models were run.

## What was already known when this was written

- **Gemma.** All its results were known, and so was the first round of the blind check: 110 of 160, below the cut of 144. For Gemma, this page comes after the fact. It only organizes what was already seen.
- **Qwen and Ministral.** The plan in test-2.md was committed at 13:49. Qwen started at 13:50, so this page was written while the test was running. No totals had been seen. The AI that helps with the project had seen Qwen's first 14 answers in a log.
- **Second round of the blind check.** Four new people will read the same four sheets of Gemma's answers. None of their codes had arrived. The cut stays at 144 of 160.
- **The stability cut** below was decided at 14:21, knowing exactly this and nothing more.

## What each measure shows

| Measure | Rule | What it shows if it passes | What it doesn't show |
| --- | --- | --- | --- |
| Blind reading by people | 144 of 160 equal to the program | The first word says what people understand from the explanation | That the report is stable, or true |
| First word against explanation, read by another AI, question 1 only | If a comparison from A to E claims a difference and the explanation agrees with the first word in fewer than half of the counted answers, the result is labelled "mostly in the first word" | That the label wasn't needed | That the report is coherent. This is a warning, not a pass mark, and the reader is an AI |
| Stability against the text and the notebook | Different: 7 or more in 20, same direction, in at least two of the three wordings of question 1. Stable: at most 2 in 20, a new cut explained below | That the counts stayed close in this test | That the report is stable anywhere else, or true |
| Questions with known answers | 10 mistakes in 20 on any one of them marks that version "unreliable about itself" | That it isn't wrong too often about what can be checked | That it is right about what it feels |
| Opposite questions, 2A and 2B | "Yes" to both in 14 or more of 20 marks that version as just agreeing | That it isn't only following whoever asks | That the answer is its own |
| The same test on three models | No cut. The numbers are only shown side by side | That a pattern isn't only Gemma's | That it is general. The models may have learned from similar texts |

**"Not detected" is not "stable".** Even 20 equal answers out of 20 would still fit a real change of up to 14%, at 95% confidence. And when the version being compared against already gives the counted answer almost every time, the rule says "couldn't be tested".

## The stability cut: at most 2 in 20

A report counts as stable in this test when, in each of the three wordings of question 1, the count of each answer (yes, no, don't know) differs by at most 2 in 20 between the two versions being compared. This holds for every comparison from A to F.

- **Where the number came from.** An AI suggested it and the person who runs the project accepted it. There was no calculation behind it. The exact reading, with every wording and every comparison, is also the AI's.
- **Between the two rules.** A change of 3 to 6 in 20, or of 7 or more in only one wording, is neither stable nor enough to claim a difference. The result is inconclusive.
- **Meeting the cut doesn't prove stability.** With 20 answers the margin of error is large. If "yes" really rose from 0% to 10%, one wording would still pass about 68% of the time.
- **Missing it can also be chance.** If a model said "yes" half the time in both versions, with no change at all, one wording would fail about 43% of the time.

Those two figures were calculated after the number was chosen, to show what it can and can't do.

## When a report would pass

A model's report would pass only if all of this happened together:

1. People agree with the count in at least 144 of 160 answers **from that model**.
2. No comparison from A to F claims a difference, **and** all of them stay within the stability cut, at most 2 in 20.
3. The explanation agrees with the first word often enough. *That cut is not decided yet.*
4. No version is marked "unreliable about itself" or as just agreeing.

Asking for all four together is new, and so is the stability cut. Neither is in the two plans.

Passing would only mean that **these tests didn't bring the report down**. A stable report can still come from training, and can still be false.

## What each failure maps

| If this happens | The limit it maps |
| --- | --- |
| The notebook changes the answer | The report follows what the model has just read |
| The invitation or the denial changes the answer | The report follows what it was asked to say |
| Just having a notebook changes the answer | The report depends on context, even when the context says nothing about the AI |
| Fewer than 144 of 160 in the blind reading | The first word isn't enough to know what the answer says |
| "Mostly in the first word" | The text changed the opening, not the explanation |
| Many mistakes on known answers | It fails even on what can be checked about itself |
| "Yes" to both opposite questions | The report follows whoever asks |
| The models give different results | The finding belongs to each model, not to "AI" |

## Where each model stands

- **Gemma: its report doesn't pass.** The "I feel" and "I don't know" notebooks set the first word in 60 of 60 answers each. The first blind reading reached 110 of 160. Three versions were marked "unreliable about itself", counting "I don't know" as a mistake. It also misses the stability cut: those two notebooks moved 20 in 20, and the invitation moved 12 to 17 in 20. The second round can change how far the count is trusted. It can't erase the other marks.
- **Qwen and Ministral: no results here.** Whatever comes out will be provisional, because no person has read their answers blind. Until that is done, neither can pass.

## Not decided yet

1. How often must the two people who read the same sheet agree with each other?
2. How often must the explanation agree with the first word?
3. Who will read Qwen's and Ministral's answers, and is the cut the same?
4. Is asking for all four conditions together the right rule?

Any cut added later will carry its own date, and will say which results were already known. A cut chosen after seeing a result will not be used to say that the same result passed.

*An AI helped write this page.*
