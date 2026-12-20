---
name: book-conventions
description: Layout, naming, linking, and code-folder conventions for writing a new DevOps AI Guidelines book or chapter, plus the archive rules and a link checker. Use before creating or restructuring a book folder, a chapter, a contents page, a code/chapter-NN folder, an image path, or a README row, and to validate links after any change.
---

# DevOps AI Guidelines: book conventions

The repository is a set of Markdown books read on GitHub. There is no website generator
and no front matter.

## Repository layout

| Path | What it is | Edit? |
|---|---|---|
| `00-ai-roadmap-for-devops/` | The learning-path hub. `01-roadmap.md` is the entry page; phase guides follow as `02-*.md` and so on | Yes |
| `NN-<series>/` at the root | Current books being written (new editions), numbered from `01-` | Yes |
| `books-archive/` | Earlier editions: the first roadmap (01), books 02–07, and the old `resources/` guides. May be outdated | No (see archive rules) |
| `assets/images/` | Shared brand assets: `versus-incident.svg` (required on every illustration), the DevOps VN icons, the README cover `repo-cover.svg`, and social images (`<name>-facebook.svg/.png`, `<name>-linkedin.svg/.png`) | Logos: no (owner-supplied). Cover: visual-designer |
| `README.md` | Repository index of books and guides | document-engineer |

Anything matched by `.gitignore` is local-only: never reference it in content, link to it,
or publish it. The house style lives in the `writing-style` skill.

## Sponsor block

The README, the roadmap, and every book's `00-contents.md` show this block near the top, centered,
with both logos from `assets/images/` (adjust the relative path to the page's folder):

```html
<p align="center"><b>Sponsored by</b></p>

<p align="center">
  <a href="https://github.com/VersusControl/versus-incident"><img alt="Versus Incident" src="../assets/images/versus-incident.svg" height="88"></a>
  &nbsp;&nbsp;&nbsp;&nbsp;
  <a href="https://devopsvn.tech"><img alt="DevOps VN" src="../assets/images/devopsvn-icon-normal.svg" height="88"></a>
</p>
```

## Archive rules

- `books-archive/` is reference material, not a source of truth. Its versions, APIs, model
  names, and commands may be outdated. Re-verify every fact or code line you reuse
  against current official docs or newly run code.
- Do not edit archived books except to fix a broken link or path.
- New books never link into `books-archive/` as required reading. A new book stands alone.
- The best finished example of the house layout is `books-archive/07-evaluating-ai-agents/`:
  copy its *structure*, not its claims.

## The roadmap hub

`00-ai-roadmap-for-devops/01-roadmap.md` is the entry point for readers. It defines five phases:
work with AI every day, add AI to your pipelines, connect AI to your infrastructure, let agents
change infrastructure safely, and run AI in production. Each phase has Goal, Learn, a project
idea, a "Done when" check, and a Security line.

- **Focus:** what matters in DevOps: using AI to build, change, and run infrastructure safely.
  Not building AI products.
- **Running example:** a *DevOps assistant* for a payment platform on AWS that takes card
  payments through Stripe (EKS, RDS PostgreSQL, Stripe webhooks into SQS, Terraform, GitHub
  Actions, CloudWatch; card data stays with Stripe). Use it in every new guide and diagram.
- **No code on the roadmap.** It describes project ideas only, as placeholders for the phase
  guides. Code belongs in the guides.
- **Prerequisites:** readers who need DevOps basics go to https://devopsvn.tech/series/.
- New books and phase guides must fit a phase: name the phase in the book's introduction, and
  add a link from the matching phase in `01-roadmap.md` when the guide is published. Phase
  diagrams live in `00-ai-roadmap-for-devops/images/`.

## Phase guides

Each roadmap phase gets its own folder at the root, numbered like the phase:

```
01-work-with-ai-every-day/        # Phase 1 (02-add-ai-to-your-pipelines/ for Phase 2, …)
├── 00-toc.md                     # title, intro, sponsor block, overview illustration, chapter list
├── 01-how-models-work.md         # "# 1. How models work"
├── 02-<slug>.md                  # "# 2. <Title>"
└── images/                       # one diagram per teaching section, named <chapter-slug>-<idea>.svg
```

- `00-toc.md` lists every planned chapter with a status (`✅ Available` or `🚧 Coming soon`), the
  phase's project idea, its "Done when" check, and its security practice, taken from the roadmap.
- Chapter files use one `#` heading `N. Title` in sentence case ("1. How models work") and `##` teaching sections. End with a short
  summary and a "Next:" line that links the next chapter.
- Place the sponsor block after the intro paragraphs, as in the roadmap.
- The roadmap links each phase to its `00-toc.md` ("Guide: …") once the first chapter is published.

## A new book

```
NN-<series>/                      # e.g. 01-evaluating-ai-agents (ask the owner for NN if not given)
├── 00-contents.md                # cover block + contents
├── 01-introduction.md            # "## Introduction" (chapter 0)
├── 02-<slug>.md                  # "## 1. <Title>"
├── ...
├── images/
│   ├── <series>.svg              # book cover, portrait, viewBox 0 0 1057.5 1687.5
│   └── <descriptive-name>.svg    # chapter diagrams
└── code/
    └── chapter-NN/               # one self-contained folder per runnable chapter
```

- **Chapter numbers:** the introduction is chapter 0, so file `02-*.md` holds `## 1. Title`.
  The code folder follows the heading number: `## 7. ...` → `code/chapter-07/`.
- **Headings:** one `##` chapter heading per file, then an italic one-line lead, then `###` sections.
- **`00-contents.md`:** copy the cover block from `books-archive/07-evaluating-ai-agents/00-contents.md`
  (centered cover image at `width="300"`, `**GUIDE**`, `#` title, `###` subtitle, one
  italic line). In the contents list, link each entry to its **file**
  (`[Build the agent](./02-build-the-agent.md)`), not to a bare `#anchor`. Bare anchors
  only work in the combined PDF, not on GitHub.
- **README row:** add the book to the "AI Learning Path for DevOps" table with its contents
  link, a one-line description, and a status (`🚧 In progress` or `✅ Available`).

## Chapter skeleton

Follow the `writing-style` skill. In short: an opening problem; a "Get the code" section when a code
folder exists; teaching sections in dependency order with expected output; one failure or
tradeoff; "Where else this applies" when useful; a 3–5 bullet summary ending in `Next:` (`### Summary` in books whose chapters use `##` titles;
`## Summary` in phase guides, whose chapters use a `#` title).

"Get the code" block:

````markdown
### Get the code

```bash
git clone https://github.com/VersusControl/devops-ai-guidelines.git
cd devops-ai-guidelines/<series>/code/chapter-NN
```

<runtime: Python version, conda env, Go version, API keys from .env.example>
Browse it at [github.com/VersusControl/devops-ai-guidelines/tree/main/<series>/code/chapter-NN](https://github.com/VersusControl/devops-ai-guidelines/tree/main/<series>/code/chapter-NN).
````

## Links

| Where | Form |
|---|---|
| Chapter → image | `![Specific alt text](./images/<name>.svg)` |
| Chapter → code file | `[run_agent.py](./code/chapter-08/run_agent.py)` |
| Chapter → chapter | `[Chapter 4](./05-record-a-test-case.md)` |
| Cover in `00-contents.md` | `https://cdn.jsdelivr.net/gh/VersusControl/devops-ai-guidelines@main/<series>/images/<cover>.svg` |
| Clone path and browse link | as in "Get the code" above |

When a folder moves or is renamed, absolute URLs break silently: search for the old path in
`cd devops-ai-guidelines/...`, `tree/main/...`, `blob/main/...`, and `@main/...`.

## Code folders

- Each `code/chapter-NN/` is a snapshot of the code at the end of that chapter. Start it by
  copying the previous chapter's folder. Do not change an earlier folder to fit a later chapter.
- Every folder has a `README.md` (purpose, setup, numbered run steps with expected output,
  which keys each step needs), a pinned `requirements.txt` or `go.mod`, a `.env.example`
  without values, and a `.gitignore` for secrets, results, logs, and caches.
- Python: 3.10+, conda env `ai-agent`, standard library first. Go: `cmd/`, `internal/`, `pkg/`, `Makefile`.
- Synthetic data only. No real hostnames, account IDs, keys, or customer data.

## Validate links

Run from the repository root after any change:

```bash
python3 -I .claude/skills/book-conventions/scripts/check_links.py              # current books and README
python3 -I .claude/skills/book-conventions/scripts/check_links.py 02-<series>  # one book
python3 -I .claude/skills/book-conventions/scripts/check_links.py --include-archive
```

It checks relative links, images, `#anchors`, and repository URLs (GitHub `tree/blob/raw/main`
and jsDelivr `@main`) against the local tree, ignoring code blocks. Exit code 1 means broken links.
It also checks plain repo-root paths (`cd 02-x/code/09`, CI `working-directory:`, Argo CD
`path:`) in Markdown code blocks, YAML, shell scripts, and Makefiles, because a folder move
breaks those silently.

Known archive issue: `books-archive/03-ai-agent-for-devops/15-production-deployment.md`
runs `cd .../code/15`, but that folder was never committed. It is missing content, not a
broken link.
