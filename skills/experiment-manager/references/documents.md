# Document set and templates

## Contents

1. Document list
2. Status tags
3. Design document `DESIGN.md`
4. Config spec `CONFIG_SPEC.md`
5. Analysis plan `ANALYSIS_PLAN.md`
6. Run plan `PLAN.md`
7. Checks when reorganizing documents

Angle brackets in the templates mark content to fill in. Sections may be added or dropped to fit the experiment, but keep each document to its own role: design discussion goes in `DESIGN.md`, the settings to be approved go in `CONFIG_SPEC.md`, the analyses to be frozen go in `ANALYSIS_PLAN.md`, and the execution steps go in `PLAN.md`.

Write the documents in the language the user works in.

---

## 1. Document list

| Document | Contents | Created | Approved or frozen |
|---|---|---|---|
| `DESIGN.md` | The user's rules, research question and main results, every decision with its basis, the list of open items, interpretation principles, references; appendices hold the discussion and verification records | When planning starts | Never frozen; revised throughout |
| `CONFIG_SPEC.md` | Pinned versions, each component's category and source, evaluation commands, validation plan, step-0 verification checklist | After the design is complete | Approved at checkpoint 0 |
| `ANALYSIS_PLAN.md` | How the main results are computed, analyses outside the plan, disclosures, open items | After the design is complete | Frozen at checkpoint 0; optionally frozen a second time before the main result is computed |
| `PLAN.md` | Folders and permissions, execution rules, each step's work and outputs, checkpoints, what the user must do, time, risks | After the design is complete | Approved at checkpoint 0 |
| `NOTES.md` | Verification and measurement notes, each with its source | From step 0 | Never frozen |
| `PROCESS.md` | Every run's command, commit and time, problems met and how they were handled, sha256 of frozen files | From step 0 | Never frozen |
| `ENV.md` | Path of the project environment, package lists, versions, hardware | Step 0 | Finalized with the report |
| `RESULTS.md` | Results reported as the analysis plan specifies, with numbers produced by scripts | During analysis | Finalized with the report |
| `REVIEW.md` | Self-review: limitations, possible errors, recommendations for the next round | After analysis | Finalized with the report |
| `MANIFEST.sha256` | sha256 of the result files | With the report | Finalized with the report |

## 2. Status tags

- **Decided, with date**: the user has made the call; do not reopen it.
- **Decided by principle**: follows directly from a rule or decision the user already made, so it needs no separate decision; name the rule. A configuration item decided this way must still be verified on the pinned version.
- **Confirmed, with source**: checked against source code, config files or the paper's text, or measured.
- **To discuss**: to be decided with the user. List the options, their basis and Claude's recommendation; the recommendation is not a decision.
- **To verify**: to be checked or measured in a later step.
- **Provisional**: waiting for an outside reply, such as the authors'; state the latest checkpoint where it must be finalized.
- **Deferred, with its stage**: belongs to a later stage. Name the stage or event that brings it up, such as "before computing the main result", and do not discuss it before then.
- **Estimate**: not yet measured.

In a document written in another language, translate the tags once and use them consistently; in Chinese, for example: 【已決定】, 【由既有規則推得】, 【已確認】, 【待討論】, 【待確認】, 【暫定】, 【延後：階段】 and 【推估】.

## 3. Design document `DESIGN.md`

**At the top**, put a status table with one row per topic and its current status, so the user can see at a glance what remains.

**Sections**:

```
## 0. Rules for working with the user
## 1. Purpose, research question and main results
## 2. Settled items
## 3. Decisions and open items
### 3.0 Overview: decided items; open items the current stage needs, kept short; later items under their stage; items closed by principle, with the rule; analyses not done now
### 3.1 onward: one section per topic, holding only the decision, its basis and the disclosures
## 4. Experiment outline
## 5. Cost estimate
## 6. Steps and checkpoints
## 7. Interpretation principles
## 8. Known technical problems
## 9. Reusable resources
## 10. References
## Appendix A: discussion records
## Appendix B: verification records
## Appendix C: timeline of the user's decisions
## Revision log
```

**How to write each open item**:

```
**<ID>: <the question in one sentence>** [<status>, <date>]
- Decision: <content>. The user's words: "<quote>"
- Basis: <source, with file and line, or the paper's section, figure or table>
- Disclosures: <where this differs from the paper or the official setup>
- The discussion before the decision is in Appendix A.<n>.
```

Never change an item's ID once it is assigned. Name sub-items as topic ID plus sub-number, such as T4-8.

## 4. Config spec `CONFIG_SPEC.md`

```
# Config spec: <experiment name>

**Status**: <draft or approved>, <date>. Any change after approval is recorded in the revision log of DESIGN.md, noting whether results had been seen at the time.

## Categories
- Official: call the official code directly and use the official configuration.
- Official with conflicting sources: the official sources disagree; one was chosen before running and noted.
- Paper: no official code exists; implemented from the paper's description.
- Setting adjustment: required because the hardware, data, camera count or evaluation tool differ; it does not change the method.
- Self-built: no official resource exists; the basis, validation and limitations are in the same row.

## Verification status
- Confirmed with source, to verify in step 0, to measure in step 2, provisional.

## Pinned versions
| Item | Version, commit or sha256 | Basis |

## 1. <component group>
| Component | Category | Official source, with file and line | Setting in this experiment | Verification status |

## 2. Evaluation
Same table, plus the full evaluation command.

## 3. Main-result analysis
| Component | Category | Basis | Setting |

## 4. Validation
List the layers, each with its criterion: equivalence with the official tool, positive control, label spot check, rerun and GPU swap, checklist test against the analysis plan.

## 5. Step-0 verification checklist
List each setting to verify on the server. After checking, fill the file and line back into the tables above.

## 6. Disclosures
Point to the disclosures in ANALYSIS_PLAN.md instead of repeating them here.
```

## 5. Analysis plan `ANALYSIS_PLAN.md`

```
# Analysis plan: <experiment name>

**Status**: <draft or frozen>.
- First freeze: <date>, sha256 <value>, recorded in PROCESS.md.
- Second freeze: <date>, sha256 <value>; covers only the open items in section 4.

## 1. Main result: <the research question in one sentence, and which analysis in the paper it corresponds to>
### 1.1 Data: unit of analysis, sample size, seeds, number of evaluations, each with its basis
### 1.2 How each sample is measured
### 1.3 How samples are aggregated to the unit of analysis
### 1.4 Statistics: method, function used, one- or two-sided, confidence intervals
### 1.5 Figures: axes, what each point represents, colors

## 2. Analyses outside this plan
List the analyses not done now. If any is done later, report it as decided after the results, with every variant tried and how the reported one was chosen.

## 3. Disclosures
Differences from the paper or the official setup, provisional values, limitations of self-built components.

## 4. Open items
List only items that change this plan. For each, state the latest point by which it must be decided, and what may not be done before then, such as computing the main result.
```

## 6. Run plan `PLAN.md`

```
# Run plan: <experiment name>
**Status**: <draft or approved>, <date>.

## Scope
## Folders: | Location | Purpose | Permission |, with earlier rounds marked read-only
## Execution rules
## Steps
### Step 0: setup and verification      | Work | Output |
### Checkpoint 0: approve the three documents, finalize provisional values, freeze the analysis plan
### Step 1: implementation and tests     | Work | Notes |
### Step 2: validation and pilot runs    | Work | Criterion |
### Checkpoint A: report validation results, measured times and the full schedule; approve long runs
### Step 3: formal runs; do not look at the main result during the runs
### Before computing the main result: the user decides the open items; second freeze
### Step 4: analysis and report
## What the user must do: | When | Item |
## Time and resources: mark which numbers are estimates and which are measured
## Known risks
```

## 7. Checks when reorganizing documents

- Back up before reorganizing, and do not delete files unless the user agrees.
- Move the discussion that led to each decision into an appendix, leaving only the decision, its basis and the disclosures in the main text. Do not change the content you move.
- Several revision-log entries from the same day may be merged into one, as long as the key point of each change is kept.
- After reorganizing, check that every path mentioned in the documents exists.
- Keep one fact in one place: when the same content appears in two documents, keep it in the one whose role it fits and replace the other copy with a pointer.
- Before adding an item to any open list, check which stage needs it, as section 6 of `SKILL.md` describes.
- Follow the user's own writing-style rules, if any, in every document.
