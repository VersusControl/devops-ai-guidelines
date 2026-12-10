# AI Roadmap for DevOps Engineers

*Five phases from using AI in your daily work to letting AI agents help build and run your infrastructure. One example platform, a clear check at the end of every phase, and security at every step.*

![AI Roadmap for DevOps Engineers: from DevOps engineer, through a starting-line check, down five phase bands; each band goes from start through its topics, its security step, and its project idea, to a phase-complete check; the path ends in three tracks: AI-assisted DevOps engineer after Phase 2, AI tooling engineer after Phase 4, and AI platform engineer after Phase 5](./images/roadmap-overview.svg)

---

Your team is asked to "start using AI." One engineer pastes a failed `terraform plan` into a chat window, another wants AI to review pull requests, and someone asks whether an agent could scale the cluster during an incident. Nobody knows what to learn first, which tasks are safe to hand to AI, or when they know enough.

Public roadmaps list a lot of topics. roadmap.sh's [AI Engineer roadmap](https://roadmap.sh/ai-engineer), for example, has more than 150, and most of them are about building AI products. This roadmap is for DevOps work: using AI to build, change, and run infrastructure safely. It has five phases. Each one answers one question, adds one capability, and ends with a check you can pass or fail.

<p align="center"><b>Sponsored by</b></p>

<p align="center">
  <a href="https://github.com/VersusControl/versus-incident"><img alt="Versus Incident" src="../assets/images/versus-incident.svg" height="88"></a>
  &nbsp;&nbsp;&nbsp;&nbsp;
  <a href="https://devopsvn.tech"><img alt="DevOps VN" src="../assets/images/devopsvn-icon-normal.svg" height="88"></a>
</p>

## The example platform

Every phase uses the same example, so you always know why a topic matters.

**The platform:** a payment platform on AWS that takes card payments through Stripe.

- A payment API runs on Amazon EKS, with its data in PostgreSQL on Amazon RDS.
- Stripe sends payment events as webhooks. They land in an Amazon SQS queue, and workers process them.
- Terraform manages the infrastructure, GitHub Actions runs CI/CD, and Amazon CloudWatch holds logs, metrics, and alarms.
- Card details go straight to Stripe. The platform stores Stripe IDs, never card numbers.

**What you grow:** a *DevOps assistant* for this platform. In Phase 1 it is a set of instructions that makes the AI tools you already use give better answers about your infrastructure. By Phase 5 it is a production service that investigates incidents, proposes infrastructure changes as pull requests, and never changes anything without human approval.

Use your own platform if you have one. The phases work the same way for any AWS workload.

## How to use this roadmap

- **This page gives the path, not the code.** Each phase lists what to learn and a *project idea*. Each phase links to its hands-on guide as it is published.
- **Each phase ends with a "Done when" check.** You finish a phase by passing its check, not by finishing the reading.
- **Testing starts in Phase 2.** An *evaluation* (eval) is a repeatable test of an AI feature. Start early, and a model update won't change your tool's behavior without you noticing.
- **Security is part of every phase.** Each phase adds one security practice that stays in place for the rest of the path. See [Security when you use AI](#security-when-you-use-ai).

**Before you start**, you should be comfortable with Linux, Git, and CI/CD, AWS at the level of deploying and debugging a service, Terraform or another infrastructure-as-code tool, containers, and basic logs, metrics, and alarms. If you need to learn DevOps from the basics first, start with the [DevOps VN series](https://devopsvn.tech/series/). AI makes a strong setup faster and a weak one fail faster. As Google's [DORA 2025 research](https://dora.dev/research/2025/dora-report/) puts it: "AI doesn't fix a team; it amplifies what's already there."

**Time:** at five or six hours a week, plan on about 2–3 weeks for Phase 1, 3–4 for Phase 2, 4–6 each for Phases 3 and 4, and 6–8 for Phase 5: four to six months in total. The order matters more than the dates.

| Phase | Question | Project idea | Security practice |
|---|---|---|---|
| [1. Work with AI every day](#phase-1-work-with-ai-every-day) | How do I get reliable help from AI on infrastructure work? | A context pack for your Terraform repo | No secrets, customer data, or card data in prompts |
| [2. Add AI to your pipelines](#phase-2-add-ai-to-your-pipelines) | How do I make AI a reliable step in CI/CD? | An AI reviewer for Terraform plans | AI output is advice: it never approves or applies |
| [3. Connect AI to your infrastructure](#phase-3-connect-ai-to-your-infrastructure) | How does AI see AWS, Stripe, and runbooks safely? | Read-only tools for the assistant | Read-only access with scoped credentials |
| [4. Let agents change infrastructure safely](#phase-4-let-agents-change-infrastructure-safely) | How do I let AI investigate and propose changes? | An incident and change agent with evals | Changes only through pull requests a human approves |
| [5. Run AI in production](#phase-5-run-ai-in-production) | How do I run the assistant like any other service? | The assistant as a traced, budgeted, audited service | Defend against prompt injection, cap spend, audit everything |

---

## Phase 1: Work with AI every day

![Phase 1: the engineer gives an AI coding tool the task, the Terraform repo's AGENTS.md, the real artifact such as a failed plan, and redacted logs; Stripe keys, AWS credentials, customer data, and card data are blocked before they reach the context; the engineer reviews the output like a pull request before anything is merged](./images/phase-1-work-with-ai.svg)

**Goal:** get reliable help from AI on infrastructure work, and understand why it fails.

**Guide:** [Phase 1: Work with AI every day](../01-work-with-ai-every-day/00-toc.md). Chapters 1 and 2 are available; more chapters are coming.

**Learn:**
- **How models work.** A *large language model* (LLM) reads *tokens* (word pieces) inside a limited *context window*. Anything outside that window doesn't exist for the model.
- **Hallucination.** Without your real data, a model fills gaps with fluent, wrong answers, such as a Terraform argument that doesn't exist in your provider version.
- **Context engineering.** Choose everything the model sees: the task, the real artifact (the failed plan, the full error, the module), and the answer format you want.
- **AI coding tools.** Claude Code, Codex, Copilot, and Cursor read a repository instruction file such as [AGENTS.md](https://agents.md/).

**Project idea:** a context pack for the platform's Terraform repo. An `AGENTS.md` explains how to plan and test changes, and lists what AI must never do, such as running `terraform apply` or deleting the RDS database. Add a few prompt templates for repeated work: reviewing a plan, explaining an IAM policy, and drafting a runbook for a growing webhook queue.

**Done when:** you have logged at least 10 real uses, and you can explain one success and one failure.

**Security:** never put Stripe keys, AWS credentials, customer data, or card data into an AI tool. Review every AI-generated change like a pull request from a new teammate.

---

## Phase 2: Add AI to your pipelines

![Phase 2: a Terraform pull request triggers the pipeline, which runs terraform plan, sends a trimmed plan to a model with a fixed answer format, and checks the answer; a valid review is posted on the pull request as advice, while an invalid answer is retried once and then reported as a failed review; a golden set of 20 past pull requests with known risks runs on every prompt or model change; a human still approves and the pipeline applies](./images/phase-2-ai-in-pipelines.svg)

**Goal:** turn a prompt that works in a chat window into a pipeline step that gives a useful, predictable result every time.

**Learn:**
- **Model APIs.** What a pipeline step sends to a model, what it costs in tokens, and how to pick a model by task, cost, and speed.
- **Structured output.** Ask for answers in a fixed format, such as JSON with set fields, so the pipeline can read them. Check the format, retry once, then report a failed review.
- **Pipeline habits.** Timeouts, retries, keys in GitHub Actions secrets or AWS Secrets Manager, and a clear rule for what happens when the model is down.
- **A golden set.** About 20 past examples with known correct answers. Run it on every prompt or model change.

**Project idea:** an AI reviewer for Terraform pull requests. It reads the plan and posts a short review: what changes, what gets destroyed or replaced, and a risk level. A replaced RDS instance or a changed security group should stand out at once.

**Done when:** on 20 past pull requests with known risks, the reviewer flags every destroyed or replaced database and queue, every review uses the fixed format, and you know the cost per review.

**Security:** AI output is advice. It never approves a pull request or runs `terraform apply`. Send the model only the parts of the plan it needs, because plans can contain sensitive values.

---

## Phase 3: Connect AI to your infrastructure

![Phase 3: the DevOps assistant connects through MCP to read-only tools: AWS servers for CloudWatch metrics, logs, and alarms and for cost data, Stripe for payment and webhook status, and a runbook search over the platform's runbooks and postmortems; each connection uses its own read-only credential, a read-only IAM role for AWS and a restricted key for Stripe, and every call is logged](./images/phase-3-connect-infrastructure.svg)

**Goal:** let AI read your AWS resources, Stripe account, and runbooks without giving it more access than it needs.

**Learn:**
- **Tool calling.** The model asks to call a function, and your code decides whether to run it. The model never runs anything itself.
- **MCP.** The *Model Context Protocol* is an open standard for connecting AI tools to systems. AWS publishes [open-source MCP servers](https://github.com/awslabs/mcp), including servers for CloudWatch and cost data, and Stripe hosts its own [MCP server](https://docs.stripe.com/mcp). Use existing servers before you build your own.
- **RAG.** *Retrieval-augmented generation* finds the right documents, such as runbooks and postmortems, and gives them to the model.
- **Least privilege for AI.** Give the assistant its own identity: a read-only IAM role for AWS and a [restricted API key](https://docs.stripe.com/keys) for Stripe, limited to what it needs.

**Project idea:** connect the assistant to read-only tools for the platform: CloudWatch metrics, logs, and alarms; AWS cost data; payment and webhook status from Stripe; and a search over your runbooks and postmortems.

**Done when:** for 10 past incidents, the assistant finds the right runbook in its top 3 results for 8 of them, answers "why is the webhook queue growing?" with real evidence, and every call it makes is logged.

**Security:** start read-only, with one scoped credential per system. Install MCP servers only from sources you trust, and pin their versions. Stripe's own documentation warns about prompt injection when its MCP server is combined with other servers, so keep the set of connected tools small.

---

## Phase 4: Let agents change infrastructure safely

![Phase 4: on the left, an alarm about a growing webhook queue starts the agent loop, which checks the queue, the workers, the database, and Stripe within a step budget; the agent proposes a fix as a Terraform pull request, the pipeline runs a plan and the AI review, a human approves, and only the pipeline applies; on the right, about 15 recorded incidents and change requests are replayed to the agent, graded, and the pass rate gates CI](./images/phase-4-safe-agents.svg)

**Goal:** let AI investigate problems and propose infrastructure changes, and prove each improvement with tests.

**Learn:**
- **Workflows vs agents.** Use fixed steps when you can. Use an *agent*, where the model picks its own next step, only when the steps depend on what it finds.
- **The agent loop.** Choose a tool, run it, read the result, and repeat. A *step budget* and timeouts set the limits.
- **Changes as pull requests.** The agent writes a Terraform change in a branch. The pipeline runs a plan, a human reviews and merges, and only the pipeline applies. This is the GitOps flow you already use, with AI as one more contributor.
- **Evaluation harness.** Record past incidents and change requests with their known answers, replay them, and grade the agent's work. Run the evals in CI on every change.

**Project idea:** an agent for the platform. When the webhook queue alarm fires, it checks the queue, the workers, the database connections, and Stripe's status, then explains the likely cause. When the fix needs an infrastructure change, such as more workers or a larger RDS instance, it opens a Terraform pull request.

**Done when:** an eval suite of about 15 recorded incidents and change requests runs in CI, a deliberately worse prompt fails the build, and the agent has no credentials that can apply changes.

**Security:** the agent proposes; a human approves. Every change goes through a pull request and your normal pipeline. The agent's identity can read and open pull requests, never apply.

---

## Phase 5: Run AI in production

![Phase 5: engineers and alarms reach the assistant through authentication and rate limits; the assistant runs on the platform's AWS account, calls its read-only tools, and sends every model call through an AI gateway with per-team budgets to a hosted model such as Amazon Bedrock or another provider; traces, cost, and an audit log of tool calls, proposed changes, and approvals flow to dashboards; prompt and model changes pass the eval gate and a canary; the assistant stays outside the systems that handle card data](./images/phase-5-production.svg)

**Goal:** run the assistant like any other production service on the platform.

**Learn:**
- **Observability.** Trace every model and tool call with OpenTelemetry's [generative AI conventions](https://opentelemetry.io/docs/specs/semconv/gen-ai/). Watch latency, errors, tokens, and cost.
- **AI gateway.** A proxy between your services and model providers that enforces budgets and routes requests to a hosted model, such as Amazon Bedrock, or another provider.
- **Safe delivery.** Version prompts and model choices like code, and ship changes through the eval gate and a canary.
- **Compliance scope.** [PCI DSS](https://www.pcisecuritystandards.org/standards/pci-dss/) applies to systems that store, process, or transmit card data. Keep the assistant and its models out of that scope.

**Project idea:** run the assistant as a service in the platform's AWS account, behind authentication and an AI gateway with budgets, with traces and cost dashboards, and an audit log of every tool call, proposed change, and approval.

**Done when:** for any incident, your dashboards show what the assistant did, what it cost, and who approved each change.

**Security:** defend against prompt injection, set hard spending limits, and keep an audit log. Use the OWASP Top 10 lists below as your checklist.

---

## Security when you use AI

AI adds new ways for things to go wrong, but the defenses are ones DevOps engineers already know: least privilege, input validation, secrets management, change review, and audit logs. Watch these risks from the first phase on.

| Risk | Example on the payment platform | What to do |
|---|---|---|
| **Data leaks** | A Stripe secret key or customer emails pasted into a prompt | Redact before sending, follow your company's AI policy, and keep keys in a secret store |
| **Card data exposure** | Payment logs with card details sent to an AI tool | Keep card data with Stripe, and keep AI tools out of systems that handle card data |
| **Prompt injection** | Hidden instructions in a webhook payload, log line, or ticket that the model follows | Treat all retrieved content as data, never as instructions. Keep tools narrow and changes behind approval |
| **Excessive agency** | An assistant with an admin IAM role or a full-access Stripe key | Read-only roles, restricted keys, one credential per system, and human approval for changes |
| **Unsafe output handling** | Model output passed straight to `terraform apply` or the AWS CLI | Treat AI output as a proposal. Changes go through a pull request and your pipeline |
| **Supply chain** | An unknown MCP server or an unpinned package in the toolchain | Use trusted sources, pin versions, and review what each tool can access |
| **Unbounded consumption** | A loop bug that burns a month's AI budget in an afternoon | Cap steps, tokens, and spend per request and per day, and alert on cost spikes |
| **No audit trail** | Nobody can say what the assistant did or who approved it | Log every model call, tool call, and approval, alongside AWS CloudTrail |

For the full lists, use the OWASP [Top 10 for LLM Applications 2026](https://genai.owasp.org/top-10-for-llm-applications-2026/) and [Top 10 for Agentic Applications 2026](https://genai.owasp.org/top-10-for-agentic-applications-2026/). For team-level policy, the [NIST AI Risk Management Framework](https://www.nist.gov/itl/ai-risk-management-framework) gives you a structure.

---

## Pick your track

| Track | Phases | At the end you can |
|---|---|---|
| **AI-assisted DevOps engineer** | 1–2 | Use AI well in daily infrastructure work, and add AI steps to your pipelines |
| **AI tooling engineer** | 1–4 | Build tested agents that investigate problems and propose infrastructure changes |
| **AI platform engineer** | 1–5 | Run AI services for many teams: gateways, budgets, observability, and security |

This roadmap does not cover training models or classic MLOps. If your work moves that way, see the [roadmap.sh MLOps roadmap](https://roadmap.sh/mlops). Certifications are optional, and vendor lists change often, so check the vendor's page before you study.

---

## Summary

- Five phases: work with AI, add AI to your pipelines, connect AI to your infrastructure, let agents change infrastructure safely, and run AI in production.
- One example, a payment platform on AWS with Stripe, and one DevOps assistant that grows through every phase.
- Each phase ends with a "Done when" check, and testing starts in Phase 2.
- Security comes with every phase: data rules, advice-only output, read-only access, human-approved pull requests, and production defenses.

**Next:** start Phase 1 this week. Write an `AGENTS.md` for one infrastructure repository you work in, and log where AI helps and where it fails. Each phase will get its own guide in this folder, linked from this page when it is published.
