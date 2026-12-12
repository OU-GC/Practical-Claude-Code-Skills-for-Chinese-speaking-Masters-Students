# Lessons behind the rules

Each case below comes from real work reproducing and extending published experiments. It says what happened, what went wrong, and which section of `SKILL.md` it belongs to. The cases only explain why the rules exist: when a new project meets a similar situation, apply the rule, not the specific values in the case. Paper names, quotations and exact values have been removed or generalized; the reasoning in each case is unchanged.

## Contents

- Configuration: cases 1 to 5
- Verification: cases 6 to 10
- Analysis: cases 11 to 15
- Execution and records: cases 16 to 19
- Discussing with the user: cases 20 to 25

---

## Configuration

**1. The main result rested on a modified version of the official method** (section 2)
- What happened: the main conclusion of a first round used an estimator Claude had modified, together with extra rules and a non-official evaluation setup. With the official estimator, the conclusion reversed.
- What went wrong: once the conditions differ from everyone else's, the result cannot be compared with the paper, and comparisons added afterwards do not fix this.
- Rule: where an official version exists, it gives the main result; your own variants are supplementary.

**2. Recommending your own choices when an official configuration exists** (section 2)
- What happened: while setting up training, Claude proposed three deviations from the official setup: a dataset variant that seemed closer to the paper, a learning-rate schedule that other papers used, and a simulator version carried over from an unmerged pull request. All three were reverted, and the plan grew messier with each change.
- Rule: a choice found only in other papers or community reports is a self-chosen setting. Recommend the official configuration and write its known problems as disclosures.

**3. Treating an example setting as the protocol** (section 2)
- What happened: a list of layer indices in a baseline's README was only the default of one setting and the tick labels of a figure. The paper actually swept a window over every layer.
- Rule: check the protocol against the paper's tables and figures and the official standard workflow, not against defaults or example commands.

**4. When porting, the evaluation protocol follows the new tool** (section 2)
- What happened: the original paper evaluated with its own number of seeds and trials on its own benchmark. On the new benchmark, the user chose the protocol of that benchmark's official evaluation tool.
- Rule: when the setting and its evaluation tool both change, follow the official protocol of the new tool, disclose the differences from the paper, and do not compare the numbers directly.

**5. Treating a mis-stated sentence as a conflicting source** (section 2)
- What happened: a paper said that one of its analyses blurs images with the same standard deviation as a separate noise experiment, whose value was given on a 0-to-1 intensity scale, while the official code set the blur width in pixels. Claude treated this as two official sources disagreeing and planned to ask the authors. On a re-check, the noise value measured pixel intensity, a different quantity from a blur width in pixels; read as a blur width, it would leave the image essentially unchanged, contradicting the paper's own description of the blur; the algorithm box gave no value; and the code's default was consistent with that description. The same algorithm box also answered a second question Claude had planned to send.
- Rule: before calling it a conflict, check the units, the algorithm box and the paper's own description of the setting's effect. When the paper gives no usable value, take it from the code and disclose.

## Verification

**6. Debugging from the source code before reading the docs** (rule 1)
- What happened: an evaluation failed with a camera-name mismatch, and Claude spent several rounds reading source code. The model card and the official docs already gave the correct command.
- Rule: check the official docs, model card, README, release notes and issues first.

**7. Conflating similar concepts** (rule 6)
- What happened: Claude put a paper's description of one perturbation in the same sentence as the code's blur width, so it read as if the paper stated that width. Earlier, Claude had also read Gaussian blur as Gaussian noise, and mixed up the σ of an intensity noise with the σ of a spatial blur.
- Rule: when two things share a name or a number, state for each one what it is, which experiment it belongs to, its unit and its source.

**8. Writing unverified choices into the plan** (section 3)
- What happened: a plan used a batch size different from the documented default, extrapolated a time estimate from runs with different flags, and used a normalization Claude had invented.
- Rule: verify each setting against the pinned source code or docs before writing it into the spec, and measure time under the same flags.

**9. Claims beyond the evidence** (section 3)
- What happened: after looking at only four groups, Claude said one quantity "moves almost in step with" another. It also said an adjustment "removes" an effect when it only reduced it. Both were corrected the same day.
- Rule: an observation on a few samples is a description. Correct an overclaim as soon as you find it, and record the correction.

**10. Imprecise citations and numbers** (section 3)
- What happened: Claude attributed a sentence from a paper's main text to its appendix, described a change from 3.7 to 4.4 as "about 15%" when it was 19% of the smaller value, and called script-generated demonstrations "human actions".
- Rule: confirm the location in the source before citing, give the raw numbers, and describe data by its actual origin.

## Analysis

**11. Being bound by the previous round's analysis framework** (section 4)
- What happened: an earlier round had built many of its own metrics, several of them flawed. When planning the next round, Claude first followed that framework. The user said the main result matters most and must be rediscussed from the paper, not from the earlier framework.
- Rule: the main results follow the original paper's analyses; self-designed analyses wait until after the experiment.

**12. Picking the strongest of several candidate values** (section 4)
- What happened: a paper computed its metric at several values of a parameter and reported the one with the strongest correlation. A simulation with five candidate values showed that when the true correlation is zero, picking the strongest raises the false-positive rate two to three times. The user decided that every candidate value is reported with equal standing.
- Rule: state in advance that every candidate value is reported. If you must choose, disclose how you chose.

**13. Treating repeated measurements as independent points** (section 4)
- What happened: in a paper's scatter plot, each point was one task under one seed, so a few dozen tasks produced about five times as many points. Points from one task are not independent, so treating every point as a separate sample overstates significance.
- Rule: the unit of analysis must match the research question; aggregate to that unit before analyzing.

**14. Presenting a project rule as academic convention** (section 4)
- What happened: Claude told the user that convention requires any analysis decided after the results to be labeled exploratory and kept out of the conclusions, and then treated details such as area handling, group differences and the choice of test as things to fix before running. The user pointed out that the paper being reproduced had fixed none of them and asked whether academia really requires this. Pre-registration turned out to be mandatory only in clinical trials and registered reports; the general requirement is full reporting.
- Rule: describe the actual convention. Fix before running only what changes the collected data; other analysis choices may come later with full disclosure.

**15. An experiment that tested a narrower claim than the paper's** (rule 2)
- What happened: the paper claimed that its metric predicts out-of-distribution generalization, and computed the correlation over trained and untrained tasks together. The reproduction used only tasks the model had been trained on, so it could test the relation only in distribution. The user noticed the gap; the plan had not stated it.
- Rule: before running, write down the claim and check what the design can test; disclose the difference and keep conclusions within it.

## Execution and records

**16. A validation test with an invented threshold** (section 5)
- What happened: a validation test used a magnitude threshold that the plan never stated, and the test failed because of it.
- Rule: validation tests check the criterion written in the plan.

**17. Missing report items** (section 5)
- What happened: the analysis code left out two descriptive report items, which were found only while writing the results report.
- Rule: once the analysis code is written, test it item by item against the reporting list in the analysis plan.

**18. Writing numbers from memory** (section 5)
- What happened: a wrong run time and a wrong claim that two quantities were "the same" entered the documents because they were written from memory.
- Rule: take times and counts from the logs; produce report numbers by script and check them with another script.

**19. Documents that grew and drifted apart** (section 7)
- What happened: every decision was written into the design document in the same turn, and some content was copied into several documents. The design document passed 1,800 lines and needed several reorganizations, and two documents ended up disagreeing about the same step.
- Rule: keep one fact in one place and point to it from elsewhere; move resolved discussion out of the main text.

## Discussing with the user

**20. Recording a question as a decision** (section 6)
- What happened: the user quoted one line from a list of options, and Claude recorded it as a decision. The user was actually asking where the suggestion came from. Claude reverted it the same day.
- Rule: without an explicit choice by the user, nothing is a decision. A quoted line without an instruction is a question first.

**21. Reading a rule too broadly** (section 6)
- What happened: the user said every analysis in the paper must be done, and Claude read it as redoing every experiment in the paper, listing seven conflicts with the existing plan. The user clarified that the rule governs the analyses run on the results, not the decided configuration.
- Rule: when unsure of a rule's scope, state your reading in one sentence and ask the user to confirm it.

**22. The count of open items kept changing** (section 6)
- What happened: Claude said seven items remained, then six, then more again, and the user asked why the number kept changing.
- Rule: keep one list with fixed IDs. When the count changes, say which item was added, closed or moved, and why.

**23. Replies too long and too technical** (section 6)
- What happened: one reply had four sections, two tables and a figure link, and the user said it was too much to digest at once. On other occasions the user asked for a one-sentence explanation.
- Rule: give a one-sentence conclusion first, ask at most one question, explain with concrete examples and small numbers, and explain each new term when it first appears.

**24. An open list that kept growing** (section 6)
- What happened: during planning, Claude kept turning analysis details, a figure's colors, the freezing procedure and its own proposals into open items, until a document cleanup listed 18 of them. The user said the list needs a boundary, otherwise the experiment never starts, and that Claude should first check whether each decision belongs to the current stage. Sorted by stage, only 2 items were left for planning.
- Rule: before raising an item, find the stage that needs it. Close what follows from existing rules, do the writing yourself, and defer later items to their stage.

**25. Adding an unrequested proposal, then presenting it as part of the plan** (section 6)
- What happened: the user asked whether some analysis details could be decided after the results with full disclosure. Claude said yes and added its own proposal to compute and report every combination side by side. The next day Claude presented it as part of the plan, and the user asked where it came from. It was removed.
- Rule: answer the question asked. Label your own proposals as yours, and do not add new analyses while planning unless the user asks.
