<p align="center">
  <img alt="DevOps AI Guidelines: use AI to build, change, and run infrastructure safely, in five roadmap phases" src="./assets/images/repo-cover.svg" width="100%">
</p>

<p align="center"><b>Sponsored by</b></p>

<p align="center">
  <a href="https://github.com/VersusControl/versus-incident"><img alt="Versus Incident" src="./assets/images/versus-incident.svg" height="88"></a>
  &nbsp;&nbsp;&nbsp;&nbsp;
  <a href="https://devopsvn.tech"><img alt="DevOps VN" src="./assets/images/devopsvn-icon-normal.svg" height="88"></a>
</p>

# DevOps AI Guidelines

A practical learning path for DevOps engineers who want to use AI to build, change, and run infrastructure safely. You get a clear order of what to learn, a project idea for every step, and the security practices that keep AI away from your secrets, customer data, and production.

## What's in this repo

| | What it is | Start here |
|---|---|---|
| 🗺️ **AI Roadmap for DevOps Engineers** | Five phases, from using AI in daily work to AI agents that help run your infrastructure. Each phase has what to learn, a project idea, a "Done when" check, and a security practice. | [Read the roadmap](./00-ai-roadmap-for-devops/01-roadmap.md) |
| 📘 **Phase guides** | A hands-on guide for each phase of the roadmap. | [Phase 1: Work with AI every day](./01-work-with-ai-every-day/00-toc.md) (in progress) |
| 📦 **Archive** | Earlier books and guides. They may be outdated. | [See the archive](#archive) |

## The roadmap at a glance

Every phase uses one example: a DevOps assistant for a payment platform on AWS that takes card payments through Stripe.

| Phase | You learn to | Project idea |
|---|---|---|
| [1. Work with AI every day](./00-ai-roadmap-for-devops/01-roadmap.md#phase-1-work-with-ai-every-day) | Get reliable help from AI on infrastructure work | A context pack for your Terraform repo |
| [2. Add AI to your pipelines](./00-ai-roadmap-for-devops/01-roadmap.md#phase-2-add-ai-to-your-pipelines) | Make AI a reliable step in CI/CD | An AI reviewer for Terraform plans |
| [3. Connect AI to your infrastructure](./00-ai-roadmap-for-devops/01-roadmap.md#phase-3-connect-ai-to-your-infrastructure) | Let AI read AWS, Stripe, and runbooks with least privilege | Read-only tools for the assistant |
| [4. Let agents change infrastructure safely](./00-ai-roadmap-for-devops/01-roadmap.md#phase-4-let-agents-change-infrastructure-safely) | Let AI investigate and propose changes as pull requests | An incident and change agent with evals |
| [5. Run AI in production](./00-ai-roadmap-for-devops/01-roadmap.md#phase-5-run-ai-in-production) | Run the assistant like any other production service | A traced, budgeted, audited service |

Security comes with every phase. See [Security when you use AI](./00-ai-roadmap-for-devops/01-roadmap.md#security-when-you-use-ai).

## Who it's for

- **DevOps, SRE, platform, and cloud engineers** who want to use AI in real infrastructure work.
- **Team leads** who need a safe, step-by-step way to bring AI into their team.

New to DevOps? Learn the basics first with the [DevOps VN series](https://devopsvn.tech/series/), then come back to Phase 1.

## Archive

Earlier editions, kept for reference. They may use outdated tools, versions, or APIs.

| Title | Type | Description |
|---|---|---|
| [AI Roadmap Overview (first edition)](./books-archive/01-ai-roadmap-for-devops/01-roadmap.md) | Roadmap | The earlier three-phase learning path and its foundation guides |
| [MCP for DevOps](./books-archive/02-mcp-for-devops/00-toc.md) | Book | Building MCP servers with Go and Kubernetes |
| [AI Agent for DevOps](./books-archive/03-ai-agent-for-devops/00-toc.md) | Book | Building an AI logging agent with LangChain |
| [AI Agent for Monitoring](./books-archive/04-ai-agent-for-monitoring/00-contents.md) | Book | The Versus SRE Agent: learn what "normal" looks like and escalate new errors |
| [AI Project Management](./books-archive/05-ai-project-management/00-toc.md) | Book | Building an AI project manager with OpenClaw |
| [SRE Agent Brain](./books-archive/06-sre-agent-brain/00-contents.md) | Book | Giving an SRE agent runbook knowledge it can retrieve during incidents |
| [Evaluating AI Agents](./books-archive/07-evaluating-ai-agents/00-contents.md) | Book | Measuring and improving a tool-using agent, with a DevOps incident agent as the example |
| [AI Guidelines for DevOps Teams](./books-archive/resources/ai-guidelines-devops-team.md) | Guide | A framework for adopting AI safely in a team |
| [We Hired an AI Junior DevOps](./books-archive/resources/ai-devops-junior.md) | Guide | How an AI assistant turned infrastructure requests into pull requests |
| [How I Use an AI Assistant to Create AWS Infrastructure](./books-archive/resources/ai-assisted-aws-infrastructure-demo.md) | Guide | A conversation with an AI assistant that builds AWS infrastructure |
| [AI Infrastructure Agent for AWS](./books-archive/resources/ai-infrastructure-agent-for-aws.md) | Guide | Managing AWS infrastructure with natural-language commands |
| [10 Essential AI Prompts for DevOps](./books-archive/resources/10-ai-prompts-devops.md) | Guide | Ready-to-use prompts for daily DevOps work |
| [AI Interview Preparation Guide](./books-archive/resources/ai-mock-interview.md) | Guide | AI-related DevOps interview questions and scenarios |
| [AWS Certification 10x Faster with AI](./books-archive/resources/aws-certification-10x-faster.md) | Guide | Using AI tools to study for AWS certifications |

## Contributing

Found a mistake, or want to write a chapter? Read the [contributing guide](./CONTRIBUTING.md).

## Support this project

If this roadmap helps you or your team, consider:

- ⭐ Starring this repository
- 💖 Sponsoring continued development

[![Sponsor](https://img.shields.io/badge/Sponsor-❤️-red?style=for-the-badge)](https://github.com/sponsors/hoalongnatsu)

## License

This project is licensed under the MIT License. See the [LICENSE](LICENSE) file for details.
