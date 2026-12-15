# Practical Claude Code Skills for Chinese-speaking Master's Students

A small collection of Claude Code skills for Chinese-speaking master's students, built for academic and research work. Each skill encodes a working pattern — not a rigid checklist — so Claude reasons from the underlying principle when a new situation comes up.

Each skill follows the [Agent Skills](https://agentskills.io/specification) format, and the repository is also a Claude Code plugin marketplace, so every skill can be installed on its own.

## Skills

| Skill | What it does | Works in |
|---|---|---|
| [`paper-reader`](#paper-reader) | Plain, evidence-cited explanations of research papers | Claude Code, claude.ai |
| [`report-writer`](#report-writer) | Working pattern for bilingual academic reports, slides and diagrams | Claude Code, claude.ai |
| [`science-confirmer`](#science-confirmer) | Search-verified answers for any empirical claim | Claude Code, claude.ai |
| [`experiment-manager`](#experiment-manager) | Planning and management rules for research experiments | Claude Code, claude.ai |
| [`cswap-successor`](#cswap-successor) | Resumes a project after an account switch or in a new conversation | Claude Code only |

### [`paper-reader`](skills/paper-reader/SKILL.md)

Plain, direct explanations of research papers for Chinese-speaking readers,
keeping analytical depth while dropping academic stiffness.

- **Conclusion first, reasoning after** — lead with the one-sentence answer;
  one coherent idea per sentence; the concrete example before the abstract name.
- **Plain voice** — cut qualifiers that only soften a sentence but keep the
  ones that report what the evidence does or does not support; no extended
  metaphors; short paragraphs (3–4 sentences); a senior-labmate-over-coffee tone
  rather than a lecturer's.
- **Layout follows the content** — tables for comparisons, lists for specs,
  data flow and claimed contributions, prose for reasoning; whatever the layout,
  causal and contrastive links stay written out in words.
- **Evidence with a locatable source** — every claim points to the section,
  figure, table or equation it comes from, with a short quote in the paper's
  own language; no guessing, no fabricated citations.
- **Never drops load-bearing facts** — training regime (full fine-tune / LoRA /
  frozen), base model and size, whether large-scale pretraining was used, and
  compute scale.
- **Inputs, outputs, and data flow precisely** — for every component, name the
  modality and representation that go in and come out, trace the end-to-end
  path, distinguish a component from what feeds it, and quote the paper's actual
  numbers.
- **Established terms only** — uses terminology the field already recognizes;
  never coins term-like phrases, and says so plainly when no standard term exists.
- **Fixed answer structure** — one-line verdict, the motivation (the gap in
  prior work), the key idea, the authors' own claimed contributions (kept
  separate), and honest limits.
- **Chinese writing style** — a built-in 中文行文風格 section aimed at fluent,
  non-translationese Chinese: one coherent idea per sentence; keep causal,
  contrastive and conditional connectives but drop additive ones; never drop the
  prepositions 以 / 把 / 對 / 被 / 將; no word-for-word structure words; concrete
  nouns and verbs; written rather than colloquial negation; no em-dash;
  parentheses only for term glosses, e.g. `attention mechanism（注意力機制）`.
  A self-check list closes the skill.

### [`report-writer`](skills/report-writer/SKILL.md)

A working pattern for writing, rewriting, and polishing academic reports — Word
(`.docx`) documents, Markdown (`.md`) files and presentation decks (`.pptx`) —
with a bilingual English/Chinese workflow.

- **Content before format** — draft each section in Markdown and review it
  before pouring it into the `.docx`/`.pptx`; plan and confirm the structure
  before writing.
- **One source of truth** — every term, stage name, number, and claim aligns to
  the canonical spec/diagram/data; fixes are applied everywhere, not just where
  pointed.
- **Faithful to the data** — write results strictly from the real numbers, no
  overclaiming, no jarring metaphors; surface contradictions instead of hiding
  them.
- **Citations are claims** — every reference must be found and opened in the
  session, never written from memory, and must actually support what it is cited
  for; unconfirmed ones go back to the user instead of into the list.
- **Tables & figures** — numbered in order, grouped, cleaned up.
- **Diagrams** — architecture / flow / framework figures authored in HTML and
  exported to PNG, with the HTML kept as the editable master.
- **Format hygiene** — no emoji, no awkward justification gaps, deliberate use
  of space; slides designed as slides, not walls of prose.
- **Manual edits are sacred** — the user edits the same file by hand, so never
  clobber their wording.
- **English first, then translate into idiomatic, academically natural
  Chinese** — re-expression, not word-for-word mapping; the Chinese keeps the
  English layout identical.
- **Language-correct tables** — no Chinese text left inside the English version.
- **Chinese writing style** — the same 中文行文風格 rules as `paper-reader`,
  applied to the Chinese version, followed by a Chinese self-check pass.

### [`science-confirmer`](skills/science-confirmer/SKILL.md)

Enforces evidence-based answers for any science, social-science, or finance
claim.

- **Search before you speak** — find evidence before answering, preferring
  high-quality sources (peer-reviewed > institutional > reputable news).
- **Honest about uncertainty** — calibrate the wording to the strength of the
  evidence; lay out both sides when findings conflict.
- **No fabrication** — never invent technical terms, never present a hypothesis
  as established fact, never fill gaps with plausible-sounding guesses.
- **Sound reasoning** — don't confuse correlation with causation; don't overuse
  parenthetical asides.

### [`experiment-manager`](skills/experiment-manager/SKILL.md)

Rules for running a research experiment from planning to reporting, whether it
reproduces a paper, ports a method to another benchmark or model, or tests a new
idea.

- **Every setting has a source** — official paper, docs and code first, accepted
  practice second, self-built settings last and labelled with their basis;
  community repos and issues are references, not sources.
- **State the claim before running** — check that the data, model and
  evaluation can actually test it, and keep conclusions within what the design
  can show.
- **Fix what shapes the data, disclose the rest** — model, configuration,
  protocol and sample are fixed before running; analysis choices made later are
  reported with every variant tried; the test set never chooses anything.
- **Statistical traps named** — post-hoc parameter choice, many comparisons,
  pseudoreplication, Simpson's paradox, training vs evaluation variance, equal
  tuning budgets, power, and confidence intervals.
- **Checkpoints with the user** — the config spec, analysis plan and run plan
  are approved before formal code; validation and pilot results before long
  runs; the main result is not looked at while runs are going.
- **Bounded discussion** — raise only the decisions the current stage needs,
  one item per turn, and record a decision only when the user explicitly makes
  it.
- **Documents and lessons** — templates for `DESIGN.md`, `CONFIG_SPEC.md`,
  `ANALYSIS_PLAN.md`, `PLAN.md` and the rest in
  [`references/documents.md`](skills/experiment-manager/references/documents.md);
  25 real cases behind the rules in
  [`references/lessons.md`](skills/experiment-manager/references/lessons.md).

### [`cswap-successor`](skills/cswap-successor/SKILL.md)

Picks up a project's progress after switching Claude accounts (for example with
claude-swap) or starting a new conversation. Run it with `/cswap-successor`; it
does not trigger on its own.

- **Rebuilds progress from local data** — project documents, `CLAUDE.md`,
  memory, and earlier Claude Code transcripts for the same folder, condensed by
  the bundled [`recall_sessions.py`](skills/cswap-successor/scripts/recall_sessions.py)
  (standard library only, Python 3.8+).
- **Changes nothing** — no edits, no commits, no starting or stopping jobs. The
  only visible effect is that it may open a Chrome window.
- **Transcripts are leads, not facts** — claims from earlier sessions are
  checked against the current files and git; old requests are background, not
  instructions; secrets are never repeated.
- **Reloads the skills used before** — knowledge and style skills only; skills
  that take actions are listed for the user to decide.
- **Checks Claude in Chrome** — the extension connects only when it is signed in
  to the same account as Claude Code. With one Chrome profile per account, the
  bundled [`chrome_profile.py`](skills/cswap-successor/scripts/chrome_profile.py)
  finds the profile of the active account and opens it if it is closed (Windows
  only). It never signs in or out, and never reads cookies or passwords.
- **Reports, then waits** — what is done, in progress and next, decisions
  already made, and what still needs confirming.

It needs Claude Code, because it reads the local transcripts under
`~/.claude/projects/`.

**Optional: set up Chrome.** Only needed if you use Claude in Chrome with more
than one Claude account; otherwise the skill skips this check. Do this once for
each account:

1. In Chrome, add a profile and sign in to it with the Google account that has
   the same email address as the Claude account. The script matches the two by
   email.
2. In that profile, install the Claude in Chrome extension.
3. Sign in to claude.ai and to the extension with that Claude account, and stay
   signed in.

After switching accounts, use the window of the matching profile instead of
signing out. On macOS and Linux the script does not run, so open the right
profile yourself.

## Installing

### Claude Code: plugin marketplace

Install any skill in one step (Claude Code 2.1.275 or later):

```
/plugin install paper-reader --marketplace OU-GC/Practical-Claude-Code-Skills-for-Chinese-speaking-Masters-Students
/plugin install report-writer --marketplace OU-GC/Practical-Claude-Code-Skills-for-Chinese-speaking-Masters-Students
/plugin install science-confirmer --marketplace OU-GC/Practical-Claude-Code-Skills-for-Chinese-speaking-Masters-Students
/plugin install experiment-manager --marketplace OU-GC/Practical-Claude-Code-Skills-for-Chinese-speaking-Masters-Students
/plugin install cswap-successor --marketplace OU-GC/Practical-Claude-Code-Skills-for-Chinese-speaking-Masters-Students
```

On older versions, add the marketplace first, then install by name:

```
/plugin marketplace add OU-GC/Practical-Claude-Code-Skills-for-Chinese-speaking-Masters-Students
/plugin install paper-reader@masters-research-skills
```

### Claude Code: copy the folders

Claude Code also discovers skills under `~/.claude/skills/` (personal) or
`.claude/skills/` (per-project). To install all of them personally:

```bash
# clone, then copy the skills into your personal skills directory
git clone https://github.com/OU-GC/Practical-Claude-Code-Skills-for-Chinese-speaking-Masters-Students.git
cp -r Practical-Claude-Code-Skills-for-Chinese-speaking-Masters-Students/skills/* ~/.claude/skills/
```

Or install just one:

```bash
cp -r Practical-Claude-Code-Skills-for-Chinese-speaking-Masters-Students/skills/report-writer ~/.claude/skills/
```

Restart Claude Code (or start a new session) after copying.

### claude.ai

Zip a skill's folder (the folder itself, such as `paper-reader/`, not only its
contents) and upload the ZIP as a custom skill in claude.ai's settings.
`cswap-successor` does not work there.

Each skill is a directory containing a `SKILL.md` with YAML frontmatter
(`name`, `description`). Claude loads it automatically and triggers it based on
the `description`.

## Repository layout

```
Practical-Claude-Code-Skills-for-Chinese-speaking-Masters-Students/
├── .claude-plugin/
│   └── marketplace.json
├── LICENSE
├── NOTICE
├── README.md
└── skills/
    ├── paper-reader/SKILL.md
    ├── report-writer/SKILL.md
    ├── science-confirmer/SKILL.md
    ├── experiment-manager/
    │   ├── SKILL.md
    │   └── references/
    │       ├── documents.md
    │       └── lessons.md
    └── cswap-successor/
        ├── SKILL.md
        └── scripts/
            ├── chrome_profile.py
            └── recall_sessions.py
```

## License

Licensed under [Creative Commons Attribution-NonCommercial-ShareAlike 4.0
International (CC BY-NC-SA 4.0)](https://creativecommons.org/licenses/by-nc-sa/4.0/).
See [LICENSE](LICENSE) and [NOTICE](NOTICE).

You are free to share and adapt this material for non-commercial purposes, as
long as you give appropriate credit and distribute your contributions under the
same license.
