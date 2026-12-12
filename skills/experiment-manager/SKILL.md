---
name: experiment-manager
description: "Planning and management rules for research experiments, covering design, configuration, verification, analysis plans, execution, records and reporting, so that configurations match the official code or the paper, analysis choices are disclosed in full, open decisions stay limited to what the current stage needs, and every step can be audited. Use this skill whenever the user plans or discusses an experiment, reproduces a paper or ports its method to another benchmark or model, chooses configurations, hyperparameters or an evaluation protocol, writes a config spec, analysis plan or run plan, decides the main results or statistical analyses, prepares training or evaluation runs, handles a problem during a run, or asks whether experimental results can be trusted, even if they never say 'experiment management'. This includes requests in Chinese such as 實驗設計, 實驗配置, 分析計畫, 主結果, 重現論文. It is not for explaining what a paper says or for polishing report prose."
license: CC-BY-NC-SA-4.0
metadata:
  author: Guanhsin OU
  version: "1.9.0"
---

# Experiment management rules

These rules cover a research experiment from planning to reporting, whether it reproduces or extends published work or tests a new idea. A conclusion is credible only when three things hold: the configuration matches what others use, every analysis choice is either fixed before the results are seen or reported in full together with how it was made, and every step can be checked. The configuration has to be right before the first run, because once the conditions differ from everyone else's, a comparison added afterwards cannot restore credibility. Most analysis choices can wait until the data exist, as long as the raw outputs are kept and every choice is disclosed.

The rules distill problems that came up repeatedly while reproducing and extending published experiments. The concrete cases behind them are in `references/lessons.md`.

| Situation | Read |
|---|---|
| Starting a project, or writing or reorganizing a design doc, config spec, analysis plan or run plan | `references/documents.md` |
| Unsure why a rule exists or how to apply it | `references/lessons.md` |

**Workflow at a glance**:

| Stage | What to decide or do | Sections |
|---|---|---|
| Planning | State the claim and check what the design can test; pin every source and version; decide only what changes the data to be collected; write the documents | 1, 2, 4, 6, 7 |
| Checkpoint 0 | The user approves the three documents; freeze the analysis plan | 5 |
| Implementation and validation | Equivalence with official tools, positive control, spot checks, measured run times | 3, 5 |
| Checkpoint A | The user approves the validation and pilot results, the measured times and the full schedule; long runs start only after this | 5 |
| Formal runs | Commit first, keep logs, do not look at the main result | 5 |
| Before the main result | Decide the items deferred to this point; freeze the analysis plan a second time | 4, 6 |
| Analysis and report | Main result first, then supplementary analyses reported in full | 4, 7 |

## 1. Top guiding principle

Every judgment rests on the eight working rules below, grouped by what they govern. Most point to the section with the details and the sources.

**Question, sources and configuration**
1. **Official sources first.** For any setting, and for any problem met during the work, check the paper, the official docs, model card, README and code, and their issues and release notes before anything else. Read the source code next, fall back to trial and error last, and report what you found.
2. **State the claim, and check that the design can test it.** Write down the claim the experiment tests, then check that the data, the model and the evaluation can actually test it. For example, tasks the model was trained on can show in-distribution behavior but not out-of-distribution generalization, and evaluation data must not leak into training or tuning. Keep conclusions within what the design can show, and disclose any gap between the claim of the original work and what yours can test. Details: sections 2 and 4.
3. **Every setting is traceable, and comparisons are made under the same setup.** Results are comparable only under the same setup, and that includes the analysis. Take each setting from the work it belongs to: a reproduced or compared method from its paper and, when you use its authors' artifacts, its code; your own new method from choices made on validation data. Use accepted practice where those are silent, and mark anything else you build with its basis, validation and limitations. Community practice is a reference, not a source. Record where every setting came from, and report every difference from the original and every disagreement between sources. Details: section 2.

**Analysis and evaluation**
4. **Choices made after seeing results are disclosed, never hidden.** Fix before running everything that shapes the data. Any choice made later is reported together with every option tried and how the reported one was chosen, and the test set never chooses anything. Pre-registration is mandatory only in some fields; transparency is required everywhere. Details: section 4.
5. **Evaluate fairly.** Measure the variation the claim is about: a claim about a method needs several training runs, not only repeated evaluations of one trained model. Give every compared method the same tuning budget, correct for or judge together the many comparisons you run, and report every result with its uncertainty. Details: section 4.

**Accuracy**
6. **Never conflate two concepts that look alike.** When two things share a name or a number, state for each one what it is, which experiment it belongs to, its unit and its source, and never mix facts from different sources in one sentence or table row without saying so. Before treating two sources as conflicting, check that they describe the same quantity. Details: section 2.

**Working with the user**
7. **Discuss only what the current stage needs.** Raise a decision only if it changes the work of the current stage. Close what follows from existing rules, do writing work without asking, and defer the rest to the stage that needs it. Details: section 6.
8. **Explain what the user may not know.** Explain any term, paper or tool the user may not have seen when it first appears; Claude often reads sources the user has not seen. Details: section 6.

Do not add your own decision frameworks or preferences on top of these. When the user adds or changes a rule, follow the new rule, and update this skill if the user asks.

## 2. Configuration: every setting needs a source

**Order of sources**:
1. Official: the paper, the official docs, the official code, and the official standard command or CI. Where an official resource exists, call the official code directly and use the official configuration.
2. Accepted practice: widely used in the field and supported by the literature.
3. Self-built: only when neither of the above exists. State its basis, validation and limitations.

Community practice, such as GitHub issues or other developers' repos, is only a reference. Cross-check it against official and paper sources; on its own it is not a basis for a setting.

**Where each setting comes from**. A result can be compared only with results obtained under the same setup. Henderson et al. (AAAI 2018) found that "implementation differences which are often not reflected in publications can have dramatic impacts on performance", and asked authors to report "all hyperparameters, implementation details, experimental setup, and evaluation methods". So:
- Decide first whether the work reproduces a paper with the authors' artifacts or replicates it from the paper alone. ACM's Artifact Review and Badging, version 1.1 (2020), calls the first reproducibility, "using the author's own artifacts", and the second replicability, "using artifacts which they develop completely independently". The choice defines what counts as a source: in a reproduction, the paper states what the authors claim and their code shows what they ran.
- Record for every setting where it came from. A gap that no source covers is your own choice and is marked as such.
- When sources disagree, first check that they describe the same quantity in the same unit, using the algorithm box and the paper's own description of the setting's effect; many apparent conflicts are wording errors. For a real disagreement, choose before running with a stated reason, disclose both values, and ask the authors if the answer would change the result. Asking is encouraged, not required.
- A choice that waits on the authors is provisional: state the latest checkpoint for finalizing it and who decides if no reply comes.

**When an official configuration exists, recommend it.** Write its known problems as disclosures, not as reasons to deviate. Your own improved variant, such as a lower-variance estimator, can only be a supplementary result. It never replaces the official version as the main result, because a main result built on your own variant cannot be compared with anyone else's.

**Things easily mistaken for the protocol**:
- A code default, an example config, a registry default or a single example command in a README can fill a value the paper leaves out, but it does not show that the paper used that value. Check the protocol against the paper's tables and figures and the official standard workflow.
- Settings carried over from earlier rounds must be re-checked against the official source before reuse. Earlier designs may be flawed, so do not accept them wholesale.

**When there is no paper to follow**, as in an original experiment, the new method's settings are your own work rather than a last resort. Choose them on validation data, record how they were chosen, and report them all. Configure each baseline from its own paper and official code, and give it the same tuning budget as your method. The main result is the analysis that tests your claim.

**When porting a method to a different setting**, such as another benchmark or another model:
- Separate the method itself from adjustments the setting forces on you. A setting adjustment is needed only because the hardware, data, camera count or evaluation tool differ, and it does not change the method.
- List every difference between the two settings as a disclosure.
- A setting in absolute units, such as a blur width in pixels, does not scale with a new input size. Keep the official value and disclose the relative change; rescaling it would be a self-built setting.
- Do not compare your numbers directly with the paper's.

**Config spec**: before running, write one row per component with its category, official source, setting and verification status. A self-built component states its basis, validation and limitations in the same row. The categories are official, official with conflicting sources, implemented from the paper, setting adjustment, and self-built. The format is in `references/documents.md`. Write the formal code only after the user approves the config spec.

## 3. Verification

Rule 1 says where to look first, and rule 6 how to keep concepts apart. The checks below make sure that what you find is used correctly.

- **Check the pinned version**: record the file and line, or the paper's section, figure, table or equation number. Confirm a quote's location in the source before citing it, and give the raw numbers rather than rough percentages.
- **Look at the paper's figures themselves**: render the figures from the PDF instead of inferring them from the text or the caption.
- **Claim only what the evidence supports**: an observation on a few samples is a description, not a pattern. When a claim turns out to go beyond the evidence, correct it at once and record the correction.
- **Describe data by its actual origin**: for example, demonstrations generated by a script are not human demonstrations.
- **Time estimates come from measurement**: measure under the same flags and settings. When several processes run at once, measure their combined throughput instead of extrapolating from one process.
- **Check again before finalizing**: before a report is final, look for upstream fixes released after the pinned version. Check the metadata declared in config files against the actual file contents, such as normalization statistics and weight shapes.

## 4. Analysis

**Main results.** When reproducing or extending a paper, the paper's own analyses are the source of the main results, and every analysis the paper ran should be done. In an original experiment, the main result is the analysis that tests the claim. Any analysis you design beyond that is supplementary and can wait until after the experiment. Re-examine the analysis frameworks built in earlier rounds, and do not let them decide this round's main results. This rule governs which analyses are run on the results. It does not change configurations that are already decided, and it does not mean redoing every experiment in the paper.

**Deciding before or after the results**. A choice made after seeing the results tends to favor the results it produced. The convention is therefore to fix in advance what can be fixed, and to report everything else in full:
- Fix before any result is seen everything that shapes the data: the model, the configuration, the evaluation protocol, the sample, the outputs to save, and when to stop. Simmons, Nelson and Simonsohn (Psychological Science, 2011) require that "Authors must decide the rule for terminating data collection before data collection begins".
- Analysis choices may be made later, as long as the report lists every variant tried and how the reported one was chosen, and does not present it as planned. The same paper requires authors to "list all variables collected" and "report all experimental conditions"; principle 4 of the ASA statement on p-values (2016) is "Proper inference requires full reporting and transparency"; the NeurIPS paper checklist asks for the training details, including how hyperparameters were chosen.
- Never choose anything on the test set: selecting on the data used for the final evaluation biases the estimate (Cawley and Talbot, JMLR 2010).
- Pre-registering the analyses is mandatory only in some fields: clinical trials must be registered before the first participant enrolls (ICMJE, since 2005), and CONSORT 2010 item 18 separates pre-specified from exploratory analyses. Elsewhere journals choose how far to require it, and the lowest level of the TOP guidelines asks only for disclosure. Never tell the user that convention requires every analysis to be fixed in advance; a stricter rule is the project's choice and should be called that.
- Freezing the main analysis before anyone looks at the main result makes the claim stronger. If the user wants this, write it into the analysis plan, freeze it, and record the file's sha256. Decisions that depend on the shape of the data but not on the main result, such as how to aggregate repeated measurements of one unit, can wait for a second freeze made before the main result is computed.
- Interpretation waits for the results. Before the experiment, there is no point in discussing which way the conclusion will go.
- Any analysis that changes the official configuration or the official estimator needs a separate decision by the user, written into the analysis plan before running.

**Statistical traps**:
- **Choosing a parameter after seeing the results** is not forbidden in academia, but it makes the result optimistic, because the chosen value is usually the one where noise happened to help. Prefer to state in advance that every candidate value is reported with equal standing; when a paper picked a value by its result, such as the best of several k, report every candidate instead of picking again. If you must choose, disclose how you chose.
- **Many comparisons**: running several tests or correlations on the same data, such as one per parameter value or per region, raises the chance that one looks significant by luck. Say how many were run, and either correct for their number, for example with the Holm or Benjamini-Hochberg procedure, or judge the set as a whole rather than its best member.
- **Unit of analysis**: the unit must match the research question. Repeated measurements of one unit, such as one task under several seeds, are not independent. Treating them as independent points overstates significance, which is called pseudoreplication. Aggregate to the unit first, then analyze.
- **Groups inside pooled data**: when the units come from groups that differ, such as task suites or datasets, a correlation over all units can come from differences between the groups rather than within them, and can even reverse inside every group, which is known as Simpson's paradox. Show the groups in figures and look within them before drawing a conclusion.
- **Sources of variation**: training runs, data splits and evaluation episodes vary for different reasons. Bouthillier et al. (MLSys 2021) found that "variance due to data sampling, parameter initialization and hyperparameter choice impact markedly the results". Repeated evaluations of one trained model measure only evaluation noise, so a claim about a method needs several training runs; with a single trained model, say that its training variance is unknown.
- **Equal tuning budget**: Lucic et al. (NeurIPS 2018) found that most of the models they compared "can reach similar scores with enough hyperparameter optimization and random restarts". Give every compared method the same search budget, and report the distribution of results rather than the best run.
- **Power**: before running, roughly estimate whether the sample size can detect an effect of the expected size.
- **Uncertainty**: report effect sizes with confidence intervals. With few runs, report interval estimates, such as stratified bootstrap confidence intervals, rather than point estimates (Agarwal et al., NeurIPS 2021).

## 5. Execution

**Checkpoints**:
- Write the formal code only after the user approves the config spec, the analysis plan and the run plan.
- Start long runs only after the user approves the validation and pilot results, the measured times and the full schedule.
- Do not look at the main result while the runs are going. Compute it only after the user has decided the open items in the analysis plan.

**Ask the user before acting** in these cases. These are default thresholds, and a project may set its own:
- a single run expected to take more than 4 GPU hours;
- more than 50 GB of new disk use;
- anything that needs sudo or system packages;
- anything that may touch other people's files or processes;
- any change to an approved configuration.

**Server environment**: when the experiment runs on a shared server, such as a lab's GPU machine, treat it as shared even when only the user is working on it at the time. Never modify the base environment or any other shared environment. Keep every operation inside the user's own project folder: the project's environment, code, downloaded models and datasets, caches and outputs. Tools that write outside it by default, such as package and model caches, are pointed to that folder. Record the environment's path in `ENV.md`.

**Validation before the formal runs**:
- Where your code overlaps an official tool, compare the outputs: bit-identical when both run deterministically, otherwise within a tolerance written in the plan before the test. Bit-identity is not always possible; PyTorch's documentation states that "Completely reproducible results are not guaranteed across PyTorch releases, individual commits, or different platforms".
- Run a positive control, a fake input or fake model whose answer is known, to confirm that the whole pipeline detects a known effect.
- For generated labels or data, draw spot-check overview figures. Claude checks every image first, then gives them to the user.
- Rerun once, and on a second device if more than one is used; the results must agree within the stated tolerance. Turn on the framework's deterministic algorithms where they exist.
- Validation tests check the criterion written in the plan. Do not invent thresholds.
- Once the analysis code is written, test it item by item against the reporting list in the analysis plan, so that every item is produced.

**Records and checks**:
- Commit before running. Directories from earlier rounds are read-only.
- Run long jobs in the background so that a dropped connection does not stop them, and keep the logs.
- Take the times and counts in reports from the logs, never from memory.
- Numbers in reports are produced by scripts and checked by another script.

**When a problem comes up during a run**: look first where rule 1 says. Every change needs an official source or accepted practice behind it. If the change would alter the approved configuration, stop and ask the user. Record the basis and the fix in the process log.

**External actions and security**:
- For anything outward-facing, such as emailing the authors or opening a GitHub issue, Claude only drafts it, and the user decides whether to send it.
- Never write passwords or credentials into documents, memory, servers or git.

## 6. Discussing with the user

- **Keep the open items bounded**. A list of open items that keeps growing means the experiment never starts. Before raising any item, ask which stage needs it.
  - Raise an item only if it changes what the current stage does. While planning, that means the data to be collected: the model, the configuration, the evaluation protocol, the sample and the saved outputs. Analysis details that can be computed from saved outputs belong to the stage that computes them.
  - Sort every candidate before showing it to the user:
    1. It follows from a rule or decision already made: close it and name the rule. Mark it decided by principle; the user can still object.
    2. It is writing Claude can do, such as a disclosure or an estimate: do it and report it as done.
    3. It belongs to a later stage: record it under that stage with its trigger, such as "before computing the main result", and leave it until then.
    4. It is a genuine choice the current stage needs: take it to the user with the options, their basis and a recommendation.
  - Do not add analyses, metrics or procedures of your own while planning unless the user asks. If one seems worth mentioning, mention it once as an optional idea for later, outside the open list, and say that it is your own idea.
  - When the list grows, sort it again instead of appending. Report how many items the current stage still needs, and aim for the point where the experiment can start.
- **One item per turn**: give a one-sentence conclusion first, then the necessary basis, then at most one question for the user. Put the full numbers and tables in the documents, and give them in the chat only when the user asks.
- **Keep one stable list of open items**: the item numbers do not change, and each update says how many items the current stage still needs. When the count changes, say which item was added, closed or moved to a later stage, and why.
- **A recommendation is not a decision**: for each item, give the options, their basis and Claude's recommendation. Record a decision only when the user explicitly chooses. When the user quotes a line from the list without saying what to do, it is usually a question, so answer it, and do not turn the answer into a new open item.
- **Recording decisions**: include the date and the user's own words. Do not reopen a decided item unless the user does.
- **When unsure of a rule's scope**, state your reading in one sentence and ask the user to confirm it. Do not widen the rule on your own.
- **Plain explanations**: use concrete examples and small numbers. Explain any term, paper, tool or data field the user may not have seen the first time it appears. When the user says they do not understand, give a more concrete explanation instead of repeating the old one.
- **Language**: reply in the user's language, and follow any writing-style rules or skills the user has set up.
- **Your own mistakes**: correct them as soon as you find them, and record them in the document's revision log.

## 7. Documents

- Write every decision, verification result and disclosure into the matching document in the same turn, not only in the chat. Chat transcripts get deleted, and the documents are what can be audited.
- **One fact, one place**: write each decision, setting or disclosure in one document, and let other documents point to it instead of copying it, because copies drift apart.
- The main text holds only the current decisions, their basis and the disclosures. Move the discussion that led to a decision, and finished verification records, into an appendix or a separate file, so that the main text stays readable.
- Tag every item with its status: decided, decided by principle, confirmed, to discuss, to verify, provisional, deferred to a named stage, or estimate.
- Record every change in the revision log, noting whether any results had been seen at the time.
- When reorganizing documents, back up first, and do not delete files unless the user agrees.
- The role of each document and its template are in `references/documents.md`.

---
*Part of "Practical Claude Code Skills for Chinese-speaking Master's Students" by Guanhsin OU — licensed under [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/).*
