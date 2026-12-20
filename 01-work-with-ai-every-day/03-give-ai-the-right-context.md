# 3. Give AI the right context

*Beyond its training data, a model knows only what you send. Send the right five things, and fewer of Chapter 2's mistakes get written in the first place.*

In [Chapter 2](./02-why-ai-gets-infrastructure-wrong.md), you asked an AI tool to "turn on encryption for the payments database". It answered with one line, `storage_encrypted = true`, and the plan for that line would have destroyed the production database. The answer was correct for the question asked. The question was missing everything that mattered: the database already exists, it holds payment data, and it must not be replaced.

Here is the same request, rewritten with that context:

```text
Task: Turn on storage encryption for the payments database
(aws_db_instance.payments) before our audit.

Facts:
- Terraform v1.17.1, AWS provider v6.75.0.
- Region: us-east-1.
- The database already exists, runs in production, holds payment data,
  and is not encrypted today.

Artifact:
<the aws_db_instance.payments block from main.tf>

Constraints:
- The database must not be destroyed or replaced, and no data may be lost.
- Don't suggest running terraform apply. Changes go through a pull request.

Answer format:
1. Can this be done in place? Link the AWS documentation.
2. The steps in order, with the Terraform change for each step.
3. The plan summary you expect for each change,
   for example "Plan: 0 to add, 1 to change, 0 to destroy".
4. Your assumptions, and anything you are not sure about.
```

AI answers vary from run to run ([Chapter 1](./01-how-models-work.md)), so you won't get the same words twice. What the request changes is what a good answer must contain. With this request, a good answer has to deal with the fact that AWS can't encrypt a running database in place, and it has to give you a plan summary you can check.

This chapter explains each part of that request, how to collect it with a few commands, and what you must never paste.

## The five parts of a good request

![A good request built from five parts: the task and what done looks like, facts such as versions and existing resources, the real artifact such as the configuration, error, or plan, constraints that say what must not happen, and the answer format you can check; each part prevents a different mistake from Chapter 2](./images/give-context-five-parts.svg)

Read the figure from top to bottom. Every good request to an AI tool has the same five parts:

| Part | What it says | Example on the payment platform | Prevents |
|---|---|---|---|
| **Task** | What you want, and what done looks like | "Turn on storage encryption for the payments database before our audit" | An answer to a different question |
| **Facts** | Versions, region, and what already exists | "AWS provider v6.75.0; the database exists and holds payment data" | Removed arguments and outdated answers |
| **Artifact** | The real configuration, error, or plan | The `aws_db_instance.payments` block | Guesses about code the model can't see |
| **Constraints** | What must not happen | "Must not be destroyed or replaced" | Valid but dangerous changes |
| **Answer format** | How the answer should look, so you can check it | "The plan summary you expect for each change" | Answers you can't verify |

You don't need all five for a quick question. "What does `max_allocated_storage` do?" needs only the task. But any request that ends in a change to real infrastructure needs all five. The task is one sentence you already have. The next sections cover the other four: where each comes from, and what to leave out.

## Facts: versions and what already exists

![Where the facts come from: terraform version run inside the repository prints the exact AWS provider version, the .terraform.lock.hcl file records the same version, terraform providers prints only the version constraint, and the existing resources and their purpose come from you; all of them go into the Facts part of the request](./images/give-context-facts.svg)

Read the figure from the left. Three sources give you the provider version, and only two of them give the exact one. The last fact comes from you.

Chapter 2's first mistake, the removed `name` argument, happened because the model didn't know your provider version. That fact takes one command to collect. Run `terraform version` inside the repository, after `terraform init`:

```text
$ terraform version
Terraform v1.17.1
on darwin_arm64
+ provider registry.terraform.io/hashicorp/aws v6.75.0
```

The last line is the exact AWS provider version your plans use. The `.terraform.lock.hcl` file records the same version. It is committed to the repository, so anyone on the team can read it, even before running `terraform init`. Here is the relevant part:

```hcl
provider "registry.terraform.io/hashicorp/aws" {
  version     = "6.75.0"
  constraints = "~> 6.75"
```

Watch out for one look-alike command. `terraform providers` prints the version *constraint* from your configuration, not the installed version:

```text
$ terraform providers
Providers required by configuration:
.
└── provider[registry.terraform.io/hashicorp/aws] ~> 6.75
```

`~> 6.75` means "6.75 or any later 6.x". That range is too wide for questions about arguments that were added or removed. Use `terraform version` or the lock file.

The other fact no command gives you is **what already exists and why it matters**. The model can't see your AWS account or your Terraform state. Say it in plain words: "The database already exists, runs in production, and holds payment data." That one sentence is what turns Chapter 2's dangerous one-line answer into a question about a migration.

## The artifact: the real thing, trimmed

![On the left, the full plan for one new database is 79 lines, and 46 of them say known after apply; filtering those out leaves 33 lines that show every value you set, the sensitive password still masked, and the plan summary; errors are pasted in full, never paraphrased](./images/give-context-trim-artifact.svg)

Send the real configuration, error, or plan, not your summary of it. A paraphrased error such as "it says the argument is wrong" loses the line number and the exact argument name, and those are what the model needs.

But send only the part that matters. [Chapter 1](./01-how-models-work.md) showed how long inputs bury the important lines. A Terraform plan is a good example. Read the figure from left to right. The plan that creates the example payments database is 79 lines long, and 46 of those lines say `(known after apply)`. These are values AWS sets when it creates the resource, such as the endpoint and the ARN. They tell the model nothing about your change.

Save the plan to a file, then filter those lines out before you paste:

```bash
terraform plan -out=tfplan
terraform show -no-color tfplan | grep -v "known after apply"
```

The filtered plan is 33 lines. It keeps every value you set, the masked password line, and the plan summary. Here is the end of it:

```text
      + max_allocated_storage                 = 200
      + password                              = (sensitive value)
      ...
      + storage_encrypted                     = true
      + username                              = "payments_admin"
    }

Plan: 1 to add, 0 to change, 0 to destroy.
```

Three rules for artifacts:

- **Errors in full.** Paste the whole error block, including the line number and the file name.
- **One resource, not the whole repo.** Send the block you are changing and the blocks it references.
- **Plans without the noise.** Use `-no-color`, because color codes turn into stray characters in a chat, and drop the `(known after apply)` lines.

## Never paste the JSON plan

![The same saved plan shown two ways: terraform show prints password as sensitive value, while terraform show -json prints the real database password in plain text; the safest fix is manage_master_user_password, which keeps the password out of Terraform so the JSON plan has none](./images/give-context-json-plan.svg)

Here is a mistake that is easy to make and hard to undo. Terraform can print a saved plan in two ways: the human-readable view, and a JSON view with `terraform show -json`. The JSON view is tempting, because it is complete and structured, and AI tools read JSON well.

It is also where your secrets are. In the example, the payments database takes its password from a variable marked `sensitive = true`. Here is the same saved plan, shown both ways:

```text
$ terraform show -no-color tfplan | grep password
      + password                              = (sensitive value)

$ terraform show -json tfplan
... "password": "Demo-Only-Not-A-Real-Secret-42" ...
```

Read the figure from top to bottom. The human-readable view masks the password. The JSON view prints it in plain text. This is documented behavior: Terraform's [`show` command reference](https://developer.hashicorp.com/terraform/cli/commands/show) says that with `-json`, "any sensitive values in Terraform state will be displayed in plain text." Paste that JSON into a chat, and the production database password has left your machine.

There are two fixes:

1. **Paste the human-readable plan, never `-json` output or state files.** State files hold sensitive values in plain text too: Terraform's [sensitive data guide](https://developer.hashicorp.com/terraform/language/manage-sensitive-data) says the state file "includes any secret values you defined in your configuration." Chapter 5 (coming soon) collects this rule with the other safety rules.
2. **Keep the password out of Terraform entirely.** Set `manage_master_user_password = true` on the database instead of `password`. The [AWS provider documentation](https://registry.terraform.io/providers/hashicorp/aws/latest/docs/resources/db_instance) describes it as letting RDS "manage the master user password in Secrets Manager." With that setting, the JSON plan's `password` field is `null`, because Terraform never sees a password at all.

The second fix is the better one. The first depends on everyone remembering a rule every time. A secret that isn't in your plan can't leak from it.

## Constraints: say what must not happen

![The same encryption task sent twice: without constraints, the answer is one line, storage_encrypted true, and the plan replaces the database; with the constraint that the database must not be replaced, a good answer says encryption can't be turned on in place and proposes a new encrypted instance through a blue/green deployment, a read replica, or a restore](./images/give-context-constraints.svg)

A constraint tells the model what a correct answer must never do. Without one, any answer that completes the task counts as correct, including Chapter 2's one-line encryption change that replaces the database.

Read the figure from the top. With the constraint "the database must not be destroyed or replaced", a one-line `storage_encrypted = true` is no longer an acceptable answer, because its plan says `must be replaced`. A good answer has to say what AWS documents in its [RDS encryption guide](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/Overview.Encryption.html): "You can't modify an existing Amazon RDS DB instance to turn on encryption or to change its KMS key. Instead, create a new DB instance that's encrypted with the KMS key that you want by using a blue/green deployment, a read replica, or a restore."

That is a migration with a cutover plan, not a one-line change. It is the conversation you needed to have.

Constraints that belong in most requests about the payment platform:

- **Stateful resources:** "The RDS database and the SQS queue must not be destroyed or replaced."
- **Permissions:** "Use least privilege. No `*` in `Action` or `Resource`."
- **Process:** "Don't suggest running `terraform apply`. Changes go through a pull request."
- **Versions:** "Use only arguments that exist in AWS provider v6.75.0."

> **Note:** A constraint is a request, not a guarantee. The model can still break it. The checks from [Chapter 2](./02-why-ai-gets-infrastructure-wrong.md) (reading the plan, `prevent_destroy`, Access Analyzer) are what enforce it.

## Ask for an answer you can check

![The answer format turns into checks: the expected plan summary is compared with the real terraform plan, listed assumptions are verified against the account and docs, documentation links are opened, and if the expected and real plan summaries differ, you stop before the pull request](./images/give-context-checkable-answer.svg)

The last part of the request decides how much work it takes to check the answer. Ask for an answer in a shape you can verify:

1. **The change itself**, limited to the resources you named.
2. **The expected plan summary**, such as `Plan: 0 to add, 1 to change, 0 to destroy`.
3. **Assumptions**, and anything the model isn't sure about.
4. **Links to the documentation** it relied on.

Read the figure from the left. Each item in the answer turns into a check.

The expected plan summary is the most useful item. Run `terraform plan` on the suggested change and compare its last line with the one the model predicted. If the model said `0 to destroy` and the plan says `1 to destroy`, the model misunderstood something about your resources. Stop there, before anything reaches a pull request.

The assumptions list helps in a different way. A model that writes "I assume the database is not part of a cluster" has told you exactly what to check. Without the list, that assumption stays hidden inside a confident answer.

The links are the quickest check. Open each one and confirm that the page says what the answer claims, for the provider version you run.

## Turn it into a template

![A reusable request template with five labeled slots, task, facts, artifact, constraints, and answer format, filled from terraform version, the configuration block, and the team's standing constraints; the template is saved in the repository so the whole team uses the same request, and it becomes part of the Phase 1 context pack](./images/give-context-template.svg)

You will write requests like this many times a week, so don't write them from scratch. Save the structure as a template in the repository, for example as `prompts/terraform-change.md`, with the standing parts already filled in. Replace each `<...>` slot before you send it:

```text
Task: <what you want, and what done looks like>

Facts:
- <paste the output of: terraform version>
- Region: us-east-1
- Existing resources this touches: <name each one, and say if it is in
  production or holds payment data>

Artifact:
<the configuration block, the full error, or the trimmed plan;
never terraform show -json output or state>

Constraints:
- The RDS database and the SQS queue must not be destroyed or replaced.
- Least privilege. No * in Action or Resource.
- Don't suggest running terraform apply. Changes go through a pull request.
- Use only arguments that exist in the provider version above.

Answer format:
1. The change, limited to the resources named above.
2. The plan summary you expect.
3. Your assumptions, and anything you are not sure about.
4. Links to the documentation you used.
```

Read the figure from the left: the slots get filled from one command, one configuration block, and the team's standing rules. When the whole team uses the same template, every request carries the same facts and constraints, and every answer comes back in a shape you can check the same way.

This template is the first piece of your Phase 1 project, the context pack. [Chapter 4](./00-toc.md) (coming soon) moves the standing parts into an `AGENTS.md` file, so AI coding tools read them automatically.

## Summary

- A good request has five parts: task, facts, artifact, constraints, and answer format.
- Get the provider version from `terraform version` or `.terraform.lock.hcl`, not from `terraform providers`. Say in plain words which resources already exist and what they hold.
- Send the real artifact, trimmed: full errors, one resource, and plans without the `(known after apply)` noise.
- Never paste `terraform show -json` output or state files. They print sensitive values in plain text. Better still, keep passwords out of Terraform with `manage_master_user_password`.
- Ask for an expected plan summary and a list of assumptions, then check both against the real plan.

**Next:** Chapter 4, "AI coding tools and `AGENTS.md`" (coming soon, see the [Phase 1 contents](./00-toc.md)), shows how to set up a repository so AI coding tools read your team's facts and constraints on their own.
