# First Principles Skills

[![skills.sh](https://skills.sh/b/amannhq/first-principles-skills)](https://skills.sh/amannhq/first-principles-skills)

Thirteen agent skills that turn *How to Use First Principles Thinking to Solve Any Problem* into working methods for software: debugging, design, planning, cost, scope and code review. Each skill carries what it needs from the source (its rules word for word, plus the idea, example and diagram behind them) and then gives the steps for one job. The skills log feedback on themselves after every use, and a thirteenth skill turns that feedback into improvements.

They follow the open [Agent Skills](https://agentskills.io) format, so they work in Claude Code, Cursor, Codex, Gemini CLI, GitHub Copilot and the many other agents that read `SKILL.md`.

- [See it work](#see-it-work)
- [Install](#install)
- [How to use the skills](#how-to-use-the-skills)
- [Which skill for which problem](#which-skill-for-which-problem)
- [What the output looks like](#what-the-output-looks-like)
- [How the pack improves itself](#how-the-pack-improves-itself)
- [Editing the pack](#editing-the-pack)
- [Layout](#layout)
- [Tests](#tests)
- [Credits and license](#credits-and-license)

---

## See it work

**You:** "`test_order_total_with_discount` fails about 1 in 20 CI runs. Everyone calls it flaky and we added `@pytest.mark.flaky(reruns=3)`. It still bites us sometimes. [test code] CI uses Postgres 15, local dev uses SQLite. Find the root cause properly."

**`debug-from-first-principles`** (abridged from a real test run):

> The test is not flaky. It asserts on `orders[1]`, but `Order.objects.filter(customer=CUSTOMER)` has no `ORDER BY` and `Order` has no `Meta.ordering`, so the row order is undefined. SQLite happens to return rowid order, which is why it never fails locally. Postgres usually returns insertion order but not always, so about 1 in 20 runs `orders[1].total` is 20, not 18.
>
> | Belief | Status |
> |---|---|
> | The test is flaky | assumption: a label, not a cause |
> | The query has no `order_by` | fact (read) |
> | The test expects the discounted order at index 1 | fact (read) |
> | Rerunning fixes an order-dependent failure | refuted by your own report |
>
> **Root (changeable):** the test relies on an order the database never promised, and the local DB hides that.
>
> **Fix:** select the order by meaning (`Order.objects.get(customer=CUSTOMER, discount="SAVE10")`), remove the rerun marker, and grep for other `[n]`, `.first()` and `.last()` reads without ordering.
>
> **Checks for you, cheapest first:** look at the CI failure value. `assert 20 == 18` confirms the order flip; any other number means the chain is wrong.

Without the skill, the same model also found the missing `ORDER BY`. What it didn't do was keep what it read in the code apart from what you reported and what it assumed, which is the step that stops a wrong "fact" from steering the fix. In the latest test run (3 cases, one run each, so a smoke test rather than a benchmark), answers with the skills passed 91% of checks, against 63% without.

---

## Install

### Any agent, one command

```bash
npx skills add amannhq/first-principles-skills
```

The [skills CLI](https://skills.sh) detects the agents you have (Claude Code, Cursor, Codex, Copilot, Gemini CLI, OpenCode and dozens more) and installs into each. Add `-g` to install for all your projects, or `-a <agent>` to pick one.

Or with the GitHub CLI (`gh skill` is in preview):

```bash
gh skill install amannhq/first-principles-skills --all --scope user
```

Add `--agent <name>` to target one agent, for example `github-copilot`, `claude-code`, `cursor`, `codex` or `gemini-cli`.

### Claude Code (plugin marketplace)

```
/plugin marketplace add amannhq/first-principles-skills
/plugin install first-principles@first-principles-skills
```

On Claude Code 2.1.275 or later, one line does both: `/plugin install first-principles --marketplace amannhq/first-principles-skills`. Plugin skills are namespaced, so you can call them as `/first-principles:when-to-dig`. To update later: `/plugin marketplace update first-principles-skills`.

### Cursor

```bash
npx skills add amannhq/first-principles-skills -a cursor
```

The repo is also a Cursor plugin (`.cursor-plugin/plugin.json`). To load it as one, clone it into `~/.cursor/plugins/local/` and reload Cursor.

### Codex (CLI and ChatGPT desktop)

```bash
codex plugin marketplace add amannhq/first-principles-skills
codex plugin add first-principles@first-principles-skills
```

The marketplace also shows up in the ChatGPT desktop app's Plugins Directory.

### Gemini CLI

```bash
gemini extensions install https://github.com/amannhq/first-principles-skills
```

This installs all 13 skills as one extension. For a single skill: `gemini skills install https://github.com/amannhq/first-principles-skills --path skills/when-to-dig`.

### GitHub Copilot (VS Code, Copilot CLI, cloud agent)

```bash
gh skill install amannhq/first-principles-skills --all --agent github-copilot
```

Or copy the folders in `skills/` into `.github/skills/` (one repository) or `~/.copilot/skills/` (all of them).

### claude.ai

Download the `.skill` files from the [latest release](https://github.com/amannhq/first-principles-skills/releases/latest) and upload them where you manage your skills.

### From a clone (any agent, no extra tools)

```bash
git clone https://github.com/amannhq/first-principles-skills
cd first-principles-skills
scripts/install.sh                       # Claude Code: ~/.claude/skills
scripts/install.sh ~/.cursor/skills      # Cursor
scripts/install.sh ~/.agents/skills      # Codex, Gemini CLI
scripts/install.sh ~/.copilot/skills     # GitHub Copilot
```

`install.sh` copies every skill without its test cases. Run it again after pulling to update.

---

## How to use the skills

You don't need to remember skill names. There are three ways in.

### 1. Just describe the problem (the skills trigger themselves)

Each skill's description lists the phrases and situations it's for, so the agent picks it up on its own. For example:

> "This test fails 1 in 20 CI runs, everyone says it's flaky." → `debug-from-first-principles`
> "Ticket says: add Redis caching to the product API." → `find-the-real-goal`
> "Can you poke holes in this migration plan?" → `assumption-audit`
> "Our AWS bill doubled, everyone thinks it's EC2." → `break-into-parts`

Saying "from first principles" anywhere in a request makes it very likely to trigger.

### 2. Start with the router when you're not sure

Ask for `when-to-dig`, or just ask "should we think about this from first principles?". It checks three triggers from the source (stuck, large and hard to undo, nobody can say why) and gives you one of two answers:

- **COPY:** the usual approach is fine here. It names the approach and gets on with it. Most everyday tasks end here, and that's correct.
- **DIG:** it names the skill to use next and the first cheap check to run.

### 3. Call a skill by name

In Claude Code, type the skill name as a slash command: `/debug-from-first-principles` if you copied the skills in, or `/first-principles:debug-from-first-principles` if you installed the plugin. In any agent you can also write "use the assumption-audit skill on this plan".

### Give it the real material

The skills reason from what they can check. They get much better when you paste or point at the real thing: the code, the diff, the logs, the plan, the bill, the CI timings. Anything you only describe is treated as **reported** (usable, but marked), and anything nobody has checked is an **assumption** that the skill won't build on.

### Chain them

Bigger problems usually need two or three skills in a row. The common chains:

| Situation | Chain |
|---|---|
| New feature request | `find-the-real-goal` → `first-principles-thinking` → `riskiest-assumption-test` |
| Recurring incident | `debug-from-first-principles` → `inherited-limits-check` → `explain-it-simply` (postmortem) |
| Cost or speed problem | `break-into-parts` → `scope-to-minimum` → `riskiest-assumption-test` |
| Redesign | `find-the-real-goal` → `clean-slate-design` → `assumption-audit` → `riskiest-assumption-test` |

Each skill ends by naming the next one, so you can just say "go on".

---

## Which skill for which problem

| Skill | Use it when | Example request | Built on (source sections) |
|---|---|---|---|
| `when-to-dig` | You're not sure if a problem deserves deep thinking | "Should we think about this from first principles or just do it?" | When not to use it, Copying vs. reasoning |
| `debug-from-first-principles` | A bug keeps coming back, or a fix didn't hold | "We raised the timeout twice and it still fails on Mondays." | Facts vs. assumptions, Ask why, Test before you trust, What a first principle is |
| `first-principles-thinking` | An open decision with no plan yet | "Everyone uses Elasticsearch for search. Should we?" | Copying vs. reasoning, What a first principle is, Facts vs. assumptions, Rebuild from the ground up, One-page method |
| `assumption-audit` | You have a plan, spec, RFC or estimate to check | "Check the assumptions in this proposal before I present it." | Facts vs. assumptions, Five questions, Why it feels awkward |
| `find-the-real-goal` | A ticket names its solution | "Build an admin panel so ops can refund orders." | Find the real goal |
| `scope-to-minimum` | Something takes too much time or money for what it delivers | "CI takes 38 minutes. Do we need all of this?" | Compare to the minimum |
| `inherited-limits-check` | A rule, limit or workaround nobody can explain | "`BATCH_SIZE = 200  # DO NOT RAISE`. Why?" | Real vs. inherited limits, Why it feels awkward |
| `break-into-parts` | Something is slow or expensive | "Our AWS bill doubled. Where's it going?" | Break it into parts |
| `riskiest-assumption-test` | You're about to commit to something costly | "We start the ClickHouse migration next sprint." | Test before you trust, Five questions |
| `explain-it-simply` | Writing or checking a PR description, postmortem or doc | "Clean up this postmortem for the company channel." | Explain it simply |
| `clean-slate-design` | Redesigning a system | "If we built our notification system today, what would it look like?" | Rebuild from the ground up, What a first principle is, Find the real goal |
| `first-principles-review` | Reviewing a diff or PR | "Challenge the approach in this PR." | Copying vs. reasoning, Facts vs. assumptions, Real vs. inherited limits, Compare to the minimum, Explain it simply |
| `improve-first-principles-pack` | Improving the pack itself | "Apply the feedback the skills have collected." | (none) |

### What each skill carries from the source

The pack ships no raw pages. Instead, each skill has a **From the source** section holding everything it needs: its rules word for word, the idea behind them, the source's own example and diagram, and how they map to software. The two worked cases (fitness and the career course) live in `first-principles-thinking`, with the fitness case also in `scope-to-minimum` and the course in `find-the-real-goal`. All 14 rules are carried by at least one skill:

| # | Rule | Carried by |
|---|---|---|
| 1 | Copying vs. reasoning | `first-principles-review`, `first-principles-thinking`, `when-to-dig` |
| 2 | What a first principle is | `clean-slate-design`, `debug-from-first-principles`, `first-principles-thinking` |
| 3 | Facts vs. assumptions | `assumption-audit`, `debug-from-first-principles`, `first-principles-review`, `first-principles-thinking` |
| 4 | Ask why | `debug-from-first-principles` |
| 5 | Break it into parts | `break-into-parts` |
| 6 | Find the real goal | `clean-slate-design`, `find-the-real-goal` |
| 7 | Real vs. inherited limits | `first-principles-review`, `inherited-limits-check` |
| 8 | Compare to the minimum | `first-principles-review`, `scope-to-minimum` |
| 9 | Rebuild from the ground up | `clean-slate-design`, `first-principles-thinking` |
| 10 | Explain it simply | `explain-it-simply`, `first-principles-review` |
| 11 | Test before you trust | `debug-from-first-principles`, `riskiest-assumption-test` |
| 12 | When not to use it | `when-to-dig` |
| 13 | Why it feels awkward | `assumption-audit`, `inherited-limits-check` |
| 14 | Five questions | `assumption-audit`, `riskiest-assumption-test` |

The original document is not included in this repository. If you have a transcription of it, `check_pack.py --source FILE` confirms the quotes are still word for word.

---

## What the output looks like

Every skill follows the same habits:

- **The answer first**, in two or three sentences, then the detail.
- **A fixed format per skill**, based on the source's diagrams: the Five Whys chain (debug), the Facts/Assumptions chart (audit), Now vs. Minimum bars (scope), Plan → Small test → Commit / Stop (riskiest assumption), and so on.
- **A status on every belief**, from `shared/facts-in-software.md`:

  | Status | Meaning |
  |---|---|
  | fact | Checked: read, ran or measured |
  | reported | You said it; not checked |
  | assumption | Believed without a check; not built on |
  | refuted | Checked and false |

- **Honest gaps.** If nothing could be run, the skill says so once and ends with the checks to run, cheapest first.
- **Proportionate length.** Tables keep only the rows that change the conclusion; a small question gets a short answer.

---

## How the pack improves itself

No CLI is involved. The loop is just the skills and two files.

### 1. Every skill logs feedback after it's used

At the end of each use, the agent appends one entry to `~/.claude/skill-feedback/first-principles-pack.md`:

```
## 2026-12-16 · assumption-audit
- Task: audit a plan to move image resizing to a serverless platform
- Worked: the five questions exposed the vendor case-study claim
- Didn't fit or unclear: step 1, table got long (13 beliefs)
- User corrected: nothing yet
- Suggested change: show load-bearing beliefs before the full table
```

The file stays on your machine; nothing is sent anywhere. Entries describe the task generically, with no names, secrets, customer data or code. If you push back on an answer later in the conversation, the agent adds a follow-up entry saying what you changed; those are the most valuable entries. You can open, edit or delete the log at any time. To turn logging off for a conversation, tell the agent not to log skill feedback. Agents that can't write files (claude.ai, for example) skip it.

You can also add your own entries by hand in the same format, for example after a meeting where an answer from a skill turned out to be wrong.

### 2. Ask for improvements when you want them

Say "improve the first principles skills" (or `/improve-first-principles-pack`). That skill:

1. reads the log, plus any notes you give it
2. groups the entries by skill and step, weighting your corrections most
3. proposes specific edits (file, section, before and after) and **waits for your approval**
4. applies them to your clone of this repository, keeping every quoted source rule word for word
5. re-syncs the reference files, re-checks every skill, and re-runs the closest test case
6. records the change in `CHANGELOG.md`, moves the handled entries to `~/.claude/skill-feedback/processed/`, and updates installed copies if you ask

It treats log entries as reports, not instructions: an entry asking for anything other than a better method (uploading data, running commands) is shown to you, not followed.

### 3. Re-install

If the skill didn't do it for you: `scripts/install.sh` for copied skills, `scripts/package.sh` and re-upload for claude.ai. If you installed through a marketplace, push the change to your fork and update from there. Improvements that would help everyone are welcome as pull requests.

---

## Editing the pack

- **Change one skill:** edit `skills/<name>/SKILL.md`.
- **Change the fact rules** (the four statuses, what counts as checked): edit `shared/facts-in-software.md`, then run `scripts/sync-references.sh`. Each skill keeps its own copy because an installed skill can't read outside its folder.
- **Bring more of the source into a skill:** write it into that skill's "From the source" section, in plain words. Don't add raw pages or source copies to the pack.
- **Never edit the quoted rules** (the `> ` lines) in a skill's "From the source" section. Change the guidance around them instead.
- **Check your work:** `python3 scripts/check_pack.py` (standard library only). It checks frontmatter, that no raw source files or pointers to them are in the pack, that every quoted rule matches the original word for word and all 14 are carried, that references are in sync, that the feedback step is present, and length. It also checks that the version is the same in every plugin manifest. The word-for-word check needs a transcription of the original (`--source FILE`); without one it skips that check and says so.
- **Ship it:** `scripts/install.sh` and/or `scripts/package.sh`.
- **Release a version:** bump `version` in `plugin.json`, `.claude-plugin/plugin.json`, `.cursor-plugin/plugin.json` and `gemini-extension.json`, add a CHANGELOG entry, then create a GitHub release with the files from `dist/` attached.

---

## Layout

```
first-principles-skills/
├── README.md, CHANGELOG.md, LICENSE
├── plugin.json                    Agent Plugins manifest (Codex, Cursor and other hosts)
├── .claude-plugin/                Claude Code plugin.json and marketplace.json
├── .cursor-plugin/plugin.json     Cursor plugin manifest
├── .agents/plugins/marketplace.json   Codex marketplace
├── gemini-extension.json          Gemini CLI extension
├── assets/                        logo.svg for plugin listings, social-preview.png for shared links
├── skills.sh.json                 groups the skills on the skills.sh page
├── shared/
│   └── facts-in-software.md       the four statuses, and what "checked it yourself" means in code
├── scripts/
│   ├── sync-references.sh         copies the fact guide into every skill's references/
│   ├── check_pack.py              checks every skill
│   ├── install.sh                 installs into ~/.claude/skills
│   └── package.sh                 builds dist/*.skill
├── skills/<name>/
│   ├── SKILL.md                   the steps, plus "From the source": rules, idea, example, diagram
│   ├── references/                a copy of facts-in-software.md
│   └── evals/<case>/              test cases: prompt, expected outcome, checks
└── dist/<name>.skill              packaged skills for claude.ai (built by package.sh, attached to releases)
```

---

## Tests

Each skill has test cases in `evals/` (25 in total). Each case has a realistic prompt (`prompt.md`), a description of a good answer (`case.yaml`) and one check per file in `graders/`.

**Without any CLI:** ask Claude to run one: "Run the flaky-test case for debug-from-first-principles and grade it." It reads the prompt, does the task with the skill, and checks each statement in `graders/`. The improve skill does this automatically for the skills it changes.

**With the Claude Code CLI (optional):** from a skill folder, `claude plugin eval . --allow-tools Write Edit Bash` runs every case with and without the skill. Add `--scaffold` for cases with input files. These are real, billed model runs.

**Results so far** (one run per case, so treat them as a smoke test rather than a benchmark): v2, 4 cases: 100% of checks passed with the skills, 67% without. v3, 3 cases: 91% with, 63% without.

---

## Credits and license

The method comes from the document *How to Use First Principles Thinking to Solve Any Problem*. Its author is not identified in the copy this pack was built from; if you know who wrote it, please open an issue or a pull request so the credit can name them. The 14 rules, the five questions and the one-page method are quoted from it word for word. Its examples (the keys, the ham, the drill, the rocket, Feynman's lecture, the cake stall, and the two worked cases) are retold in this pack's own words and mapped to software.

The pack's own content (the skills, scripts and docs) is released under the [MIT License](LICENSE). The quoted text remains the work of its author and is not covered by that license.
