# Phase 1: Work with AI every day

*Get reliable help from AI on infrastructure work, and understand why it fails.*

This is the hands-on guide for Phase 1 of the [AI Roadmap for DevOps Engineers](../00-ai-roadmap-for-devops/01-roadmap.md). You already use AI tools, or you will soon. This phase teaches how they work and why they get Terraform and AWS questions wrong.

It also shows how to give them what they need to get it right, without leaking secrets or payment data.

<p align="center"><b>Sponsored by</b></p>

<p align="center">
  <a href="https://github.com/VersusControl/versus-incident"><img alt="Versus Incident" src="../assets/images/versus-incident.svg" height="88"></a>
  &nbsp;&nbsp;&nbsp;&nbsp;
  <a href="https://devopsvn.tech"><img alt="DevOps VN" src="../assets/images/devopsvn-icon-normal.svg" height="88"></a>
</p>

## The path through this phase

![Phase 1 path: six chapters in order, from how models work, through why AI gets infrastructure wrong, giving AI the right context, AI coding tools and AGENTS.md, and using AI safely, to building the context pack for the payment platform's Terraform repo; a security note runs under every chapter](./images/phase-1-overview.svg)

Read the figure from left to right. The first two chapters explain how a model works and why it gets infrastructure wrong. The next two show how to give it the right information. Chapter 5 sets the safety rules, and Chapter 6 puts everything together in one project. The security note under every chapter is a reminder that safety isn't a separate step.

## Chapters

| # | Chapter | What you'll be able to do | Status |
|---|---|---|---|
| 1 | [How models work](./01-how-models-work.md) | Explain tokens, the context window, what a model can't see, and why the same question gets different answers | ✅ Available |
| 2 | [Why AI gets infrastructure wrong](./02-why-ai-gets-infrastructure-wrong.md) | Spot made-up Terraform arguments, outdated AWS answers, and destructive changes before they reach a pull request | ✅ Available |
| 3 | [Give AI the right context](./03-give-ai-the-right-context.md) | Turn a vague question into a request with the real plan, error, constraints, and an answer you can check | ✅ Available |
| 4 | AI coding tools and `AGENTS.md` | Set up a repository so AI tools follow your team's rules | 🚧 Coming soon |
| 5 | Use AI safely | Keep secrets, customer data, and card data out of every prompt | 🚧 Coming soon |
| 6 | Build your context pack | Finish the Phase 1 project and pass its check | 🚧 Coming soon |

## The example platform

Every chapter uses the roadmap's example: a payment platform on AWS that takes card payments through Stripe.

- A payment API runs on Amazon EKS, with PostgreSQL on Amazon RDS.
- Stripe webhooks land in an Amazon SQS queue, and webhook workers process them.
- Terraform manages the infrastructure.
- Amazon CloudWatch holds logs, metrics, and alarms.

Card details go straight to Stripe and never touch the platform.

## What you finish with

- **Project:** a context pack for the platform's Terraform repo. An `AGENTS.md` explains how to plan and test changes, and lists what AI must never do, such as running `terraform apply` or deleting the RDS database. A few prompt templates cover repeated work: reviewing a plan, explaining an IAM policy, and drafting a runbook for a growing webhook queue.
- **Done when:** you have logged at least 10 real uses of AI, and you can explain one success and one failure.
- **Security:** no Stripe keys, AWS credentials, customer data, or card data ever go into an AI tool. Review every AI-generated change like a pull request from a new teammate.

Start with [Chapter 1: How models work](./01-how-models-work.md).
