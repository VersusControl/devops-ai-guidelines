---
name: writing-style
description: House voice, sentence style, structure, and formatting rules for every DevOps AI Guidelines page — the roadmap, phase guides, book chapters, and README text. Use before drafting or editing any Markdown content in this repository.
---

# DevOps AI Guidelines: writing style

Write like a good O'Reilly book: technically rich, immediately useful, and readable by anyone
with working DevOps experience. No academic filler, no marketing.

## Voice

- The narrator is a senior DevOps engineer who has done the work, sitting next to the reader.
  Use "you" when teaching. Use "I" only when a real story needs it.
- **Conversational, not casual.** Contractions and short sentences are fine. No slang, memes, or forced humor.
- **Confident, not arrogant.** State things clearly. When something is uncertain, say so.
- **Practical.** Every concept connects to something the reader will build, operate, or decide.
- **Honest.** Name what doesn't work and the tradeoffs. Stay constructive.
- **Simple words.** "Use" not "utilize", "start" not "commence". Use a technical term only when it is
  the right term, and define it on first use.

## Sentences and paragraphs

- Aim for 15–25 words per sentence. Split long compound sentences.
- One idea per paragraph. "Additionally" or "Furthermore" usually means a new paragraph.
- Lead with the point, then support it.
- Prefer active voice: "The agent opened a pull request", not "A pull request was opened".

## Structure

- **Pages are scannable.** Short sections, clear headings under about 10 words, and lists for
  sets of items. Numbered lists only when order matters. Keep list items parallel.
- **Book chapters** follow: an opening problem (1–3 paragraphs), the teaching, a hands-on part,
  at least one failure story or tradeoff, and a 3–5 bullet summary that ends with "Next:".
- **One illustration per teaching section.** Every `##` section that explains a concept, a flow,
  or a decision has its own diagram, placed right under the heading or beside the text it explains,
  with specific alt text, and the prose reads the figure ("Read the figure from the left…").
  Summaries and short navigation sections don't need one. A contents page gets one overview
  illustration of the whole guide.
- **Roadmap and overview pages** stay brief: a short intro, a summary table, and a short block per
  phase. Link out to the full guide instead of teaching everything on the page.

## Teaching

- **Show, then explain.** Start with the concrete situation, then define the concept.
- **Use the running example.** The running example is a DevOps assistant for a payment platform
  on AWS that takes card payments through Stripe. Use it instead of abstract examples.
- **DevOps first.** Teach how AI helps build, change, and run infrastructure: Terraform, pipelines,
  AWS, incidents, cost. Keep AI-product topics only where a DevOps task needs them.
- **Name the tradeoffs.** Say what you gain, what you lose, and when the other choice is better.
- **Security is part of the lesson.** When a step touches credentials, customer or payment data,
  infrastructure changes, or AI tools, say what keeps it safe.

## Links and sources

- No "Sources", "References", or "Additional Resources" section. Link each source inline, on the
  claim it supports, using the official page.
- Readers who need DevOps basics: link https://devopsvn.tech/series/.

## Code and configuration (when a page has code)

- Code blocks are runnable or clearly marked as abbreviated (`# ...`).
- Comments explain why, not what.
- Show the minimal working configuration first, then expand. Explain each key field.
- Never put real keys, account IDs, hostnames, or customer data in examples.

## Terms

- Put a new term in *italics* on first use with a short, practical definition.
- Don't define terms the audience knows (API, JSON, HTTP, Terraform, CI/CD).

## Avoid

- Filler: "it's worth noting that", "it's important to understand that", "as mentioned earlier".
- Hedging without a reason: say when something applies.
- Repeating a point in new words. Reinforce with a new example instead.
- Hype: "revolutionary", "game-changing", "cutting-edge", "powerful". Use numbers instead.
- Apologizing for complexity: just explain it clearly.

## Formatting

| Element | Convention |
|---|---|
| New terms | *Italic* on first use |
| Code, commands, tools, file names | `Constant width` |
| UI elements | "Quoted" (click "Save") |
| Emphasis | *Italic*, sparingly |
| Callouts | Blockquotes starting with **Tip:**, **Warning:**, or **Note:** |

## The golden rule

Before keeping a paragraph, ask: does this help the reader build something or make a better
decision? If not, cut it.
