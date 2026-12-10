# Contributing to DevOps AI Guidelines

Thanks for helping. This repository is a learning path for DevOps engineers who use AI to build, change, and run infrastructure safely. Every page is meant to be clear, correct, and safe to follow, so contributions are reviewed with those three goals in mind.

## Ways to help

| You want to | Do this |
|---|---|
| Report a mistake: a wrong command, an outdated version, a broken link, a confusing sentence | [Open an issue](https://github.com/VersusControl/devops-ai-guidelines/issues/new) with the page, the line, and what is wrong |
| Fix a small mistake | Open a pull request with the fix |
| Suggest a topic or a new chapter | Open an issue first, and say which [roadmap phase](./00-ai-roadmap-for-devops/01-roadmap.md) it belongs to |
| Write a chapter or a diagram | Open an issue first, so we can agree on the outline before you write |
| Share how you used a guide at work | Open an issue. Real stories, with sensitive details removed, help us improve the guides |

## How the repository is organized

| Path | What it is |
|---|---|
| `00-ai-roadmap-for-devops/` | The roadmap: five phases, from using AI every day to running AI in production |
| `01-work-with-ai-every-day/`, `02-…` | One folder per roadmap phase: `00-toc.md`, numbered chapters, and `images/` |
| `assets/images/` | Shared images: logos, the README cover, and social images |
| `books-archive/` | Earlier editions. They may be outdated and are not updated, except to fix broken links |

## Writing guidelines

- **Teach DevOps work.** Show how AI helps build, change, and run infrastructure: Terraform, pipelines, AWS, incidents, and cost.
- **Use the running example.** Chapters use one example: a DevOps assistant for a payment platform on AWS that takes card payments through Stripe. It has a payment API on Amazon EKS, PostgreSQL on Amazon RDS, Stripe webhooks in an Amazon SQS queue, Terraform, GitHub Actions, and Amazon CloudWatch.
- **Write plainly.** Use short sentences and simple words, and define each new term the first time it appears. Avoid hype words such as "revolutionary" or "game-changing".
- **Show, then explain.** Start from a real situation, then explain the concept behind it.
- **One illustration per teaching section.** Every `##` section that explains a concept or a flow has its own diagram, and the text tells the reader how to read it.
- **Link sources inline.** Link each fact to its official source on the sentence it supports. Don't add a "Sources" or "References" section.
- **Use sentence case for headings**, for example "# 2. Why AI gets infrastructure wrong".

## Accuracy

- **Verify every fact.** Check versions, limits, prices, and dates against official documentation, and link to it.
- **Run every command and paste real output.** If you shorten output, say so. Never invent output.
- **Name the versions you tested,** for example "Terraform 1.17 and the AWS provider v6.75".
- **Treat the archive as history.** If you reuse an idea from `books-archive/`, check it again against current documentation first.

## Security

These rules protect you, your company, and readers who copy the examples:

- **No secrets or real data.** Never include API keys, tokens, real AWS account IDs, hostnames, customer data, or card data. Use documentation placeholders such as the account ID `111122223333`.
- **Safe by default.** Examples use read-only access and least privilege. Changes go through a pull request that a human approves.
- **Mark shortcuts.** If an example takes a local-only shortcut, say so, and show the production-ready choice next to it.
- **Report security problems privately.** If you find a security problem in an example, don't open a public issue. Contact the maintainer privately through [GitHub](https://github.com/hoalongnatsu).

## Diagrams

- Diagrams are standalone SVG files in the chapter's `images/` folder. Don't paste SVG markup into Markdown.
- Use a white background, the house colors, and plain text labels. Don't add decorative tags or badges.
- Include the Versus Incident logo from `assets/images/versus-incident.svg`, small, in the bottom-right corner. Copy its markup into the SVG, because GitHub doesn't load images referenced from inside an SVG.
- Give every diagram specific alt text in the Markdown, and set the same text as the SVG's `<desc>`.
- Check the diagram at about 760 px wide, the width of a GitHub page.

## Before you open a pull request

1. Read your changes on GitHub's preview, or in any Markdown viewer.
2. Check every link and image path. The repository includes a link checker that needs only Python 3. Run it from the repository root:

   ```bash
   python3 -I .claude/skills/book-conventions/scripts/check_links.py
   ```

3. Check the security list above once more.
4. In the pull request, describe what changed, why, and how you verified it.

## License

By contributing, you agree that your contributions are licensed under the [MIT License](./LICENSE).
