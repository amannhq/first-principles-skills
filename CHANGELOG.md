# Changelog

## 2026-12-16 · 3.1.0: easier to find

- **Renamed `think-from-first-principles` to `first-principles-thinking`**, so the skill matches the most common search for this method on skills.sh and `gh skill search`. Its description now opens with "First principles thinking for software." Update a copied install by removing the old folder and installing again; plugin installs pick up the new name when they update.
- Repository topics now cover the searches people use (first-principles-thinking, mental-models, problem-solving, root-cause-analysis, critical-thinking, debugging, decision-making).
- Listed on skills.sh (grouped into six sections by `skills.sh.json`) and tagged for the Gemini CLI extension gallery.

## 2026-12-16 · 3.0.0: public release

- Published at github.com/amannhq/first-principles-skills under the MIT License, with credit to the source document. The quoted rules stay the work of its author.
- One repository, installable everywhere:
  - `plugin.json`: Agent Plugins standard, for Codex, Cursor and other hosts
  - `.claude-plugin/`: Claude Code plugin and marketplace
  - `.cursor-plugin/plugin.json`: Cursor plugin
  - `.agents/plugins/marketplace.json`: Codex marketplace
  - `gemini-extension.json`: Gemini CLI extension
  - `skills/`: read directly by `npx skills add` and `gh skill install`
- Every skill declares `license: MIT` (the Agent Skills spec recommends it).
- README: install steps for each tool, and a credits and license section. The improve skill now finds any clone of the repository and handles marketplace installs.
- `check_pack.py` checks that the manifests parse and agree on the version.

## 2026-12-16 · v3: no raw pages in the pack

- **Source folded into the skills.** Each skill's "Source rules (verbatim)" block became a **From the source** section: its rules word for word (unchanged, all 30 quoted lines kept), plus the idea behind them, the source's own example and diagram, and how they map to software. `think-from-first-principles` now carries both worked cases (fitness and the career course); `scope-to-minimum` and `find-the-real-goal` carry the one that fits them; `first-principles-review` maps each of its five rules to the source's example.
- **Raw pages removed from the pack:** `shared/pages/` (8 files), `shared/rules-raw.md`, `shared/source-text.md`, and their copies in every skill's `references/` (36 files in all). The originals stay next to the pack, unchanged. Each skill's `references/` now holds only `facts-in-software.md`.
- **No more pointers to the raw text:** removed the "Full source text: … (Sections …)" footers and every "Section NN" reference. `when-to-dig`'s routing table now gives each skill's core move, so it still works when a skill isn't installed.
- **check_pack.py:** fails on any raw source file or pointer inside the pack; checks quotes word for word against the original transcription next to the pack (or `--source FILE`), and that all 14 rules are carried by some skill.
- **sync-references.sh** copies only the fact guide; **improve-first-principles-pack** and the README describe the new layout.
- **Re-test** (3 cases, one run each, with skill): 19/21 checks (91%) vs 21/21 last round; without skills 63%. The routing answer got shorter (248 words, from 326). Two misses: the flaky-test run tagged its own inference "reported", and the Lambda run argued from a right-sized EC2 baseline instead of making the steady-load point. With one run per case, neither can be pinned on the change.
- **Fix from that re-test (not re-tested):** "reported" now means stated by a person only. The model's own inferences, and what it remembers about how a tool behaves, are assumptions unless it quotes the docs. Changed in `shared/facts-in-software.md` and the debug skill's step 3.

## 2026-12-16 · v2

From the analysis of the first test round (3 sample cases, with and without the skills):

- **All skills:** added a "Length" section. Open with the answer in two or three sentences, and keep tables to the rows that change the conclusion. Answers with the skills were up to 50% longer than without.
- **All skills:** added "After you finish: leave feedback on this skill". The agent appends one entry to `~/.claude/skill-feedback/first-principles-pack.md` after each use, plus a follow-up entry when the user corrects the output.
- **shared/facts-in-software.md:** replaced the two-way fact/assumption tag with four statuses (fact, reported, assumption, refuted). The first round produced awkward tags like "fact (refuted)", and tagged what the user said as fact. Pasted code counts as read; what the user says about their system is reported.
- **debug-from-first-principles, think-from-first-principles, assumption-audit:** use the four statuses in their tables.
- **assumption-audit:** the table holds high- and medium-load beliefs only; low-load ones go in one line. The first round produced a 13-row table.
- **when-to-dig:** "Nobody can say why" now applies to practices, not to unexplained symptoms (which belong under "stuck"). When the user only asks copy-or-dig, answer briefly with the first checks and offer the next skill instead of running it (the first round produced a 686-word answer to a yes/no question).
- **New skill: improve-first-principles-pack.** Reads the feedback log, proposes edits for approval, applies them while keeping quoted rules word for word, re-checks, re-tests, archives handled feedback.
- **New scripts:** `check_pack.py` (standard library only), `install.sh`, `package.sh`.
- **Tests:** new checks for length, statuses and the feedback entry on three cases; a new case for the improve skill (25 cases in total).

From the feedback entries the second test round's runs wrote (applied after that round, not re-tested):

- **debug-from-first-principles:** when you can't run the proof, still write the exact test, mark it "not run", and name the result that would prove the chain wrong. The Output template gains a "Checks for you, cheapest first" section. (The flaky-test run: "Step 5 assumes you can run code… the Output template has no slot for the checks list.")
- **assumption-audit:** beliefs that stand or fall together, such as a claim and its only evidence, can share one five-question block. (The Lambda run grouped the 60% claim with the case study behind it.)
- **shared/facts-in-software.md:** a qualifier like `refuted (as worded)` is allowed; stacked statuses like "fact (refuted)" are not. (The Lambda run: "no way to cite 'refuted as worded' cleanly.")

## 2026-12-16 · v1

- Twelve skills built from the source: when-to-dig (router), debug-from-first-principles, think-from-first-principles, assumption-audit, find-the-real-goal, scope-to-minimum, inherited-limits-check, break-into-parts, riskiest-assumption-test, explain-it-simply, clean-slate-design, first-principles-review.
- Shared references: the 14 rules word for word, the full source text, and facts-in-software.md.
- 24 test cases with 104 checks.
