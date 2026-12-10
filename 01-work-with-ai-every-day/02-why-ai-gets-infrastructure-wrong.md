# 2. Why AI gets infrastructure wrong

*AI writes Terraform that looks right. Some of it fails at once, some fails quietly, and some would destroy a database. Learn to tell them apart before they reach a pull request.*

You ask an AI tool for three small changes to the payment platform's Terraform:

1. Give the PostgreSQL database a name and turn on storage autoscaling.
2. Fix the webhook workers' `AccessDenied` error on the SQS queue (the cause you found in [Chapter 1](./01-how-models-work.md)).
3. Turn on encryption for the payments database before the next audit.

All three answers come back fast, well formatted, and confident. The first one fails `terraform validate`. The second one passes every Terraform check and applies cleanly, and the queue keeps growing. The third one also passes `terraform validate`, but if you applied it, Terraform would destroy the production database and create a new, empty one.

This chapter explains why each answer went wrong and how to catch each kind of mistake before it reaches a pull request. The examples use real output from Terraform 1.17 and the AWS provider v6.75.

## Loud, quiet, and dangerous mistakes

![Three kinds of AI mistakes in Terraform: loud mistakes such as arguments that don't exist fail at terraform validate; quiet mistakes such as a misspelled IAM action pass validate, plan, and apply but still don't work; dangerous mistakes such as a change that forces replacement pass validate and only show up in the plan](./images/why-ai-gets-it-wrong-three-kinds.svg)

AI mistakes in infrastructure code come in three kinds. What separates them is *where* they get caught, if they get caught at all.

Read the figure from top to bottom:

- **Loud mistakes** fail on their own. Terraform rejects the code at `terraform validate`. They cost a few minutes, but they can't hurt you.
- **Quiet mistakes** pass every Terraform check. Terraform validates them, plans them, and applies them. The change just doesn't do what you asked, and you find out from the next alarm.
- **Dangerous mistakes** are valid code that does something you didn't want, such as replacing a database. Only the plan shows it, and only if you read it.

All three have the causes you saw in [Chapter 1](./01-how-models-work.md). The model writes what is *likely*, not what is checked. Its knowledge stops at its training cutoff. And it can't see your provider version or your live resources unless you put them in the request.

The rest of this chapter takes each kind in turn, with an example from the payment platform: removed and invented arguments (loud), an outdated engine version and a misspelled IAM action (quiet), and a forced database replacement (dangerous). It ends with one more pattern, a fix that works but grants far too much, and the checks that catch all of them.

## Arguments that don't exist, or don't exist anymore

![An AI suggestion built from older Terraform code uses the argument name on aws_db_instance, which the AWS provider removed in version 5 in favor of db_name, plus a made-up storage_autoscaling argument; terraform validate with provider 6.75 rejects both with Unsupported argument](./images/why-ai-gets-it-wrong-removed-argument.svg)

Here is the database block the AI wrote for the first request:

```hcl
resource "aws_db_instance" "payments" {
  identifier          = "payments"
  engine              = "postgres"
  instance_class      = "db.t3.medium"
  allocated_storage   = 50
  name                = "payments"   # the database name
  storage_autoscaling = true         # turn on storage autoscaling
}
```

And here is what `terraform validate` says with the current AWS provider:

```text
Error: Unsupported argument

  on main.tf line 6, in resource "aws_db_instance" "payments":
   6:   name                = "payments"   # the database name

An argument named "name" is not expected here.

Error: Unsupported argument

  on main.tf line 7, in resource "aws_db_instance" "payments":
   7:   storage_autoscaling = true         # turn on storage autoscaling

An argument named "storage_autoscaling" is not expected here.
```

The two errors look the same, but they have different causes. Read the figure from the left:

- **`name` used to exist.** The AWS provider's [version 5 upgrade guide](https://registry.terraform.io/providers/hashicorp/aws/latest/docs/guides/version-5-upgrade) says: "Change `name` to `db_name` in configurations as `name` no longer exists." Years of public Terraform code still use `name`, and the model learned from all of it.
- **`storage_autoscaling` never existed.** The model invented a name that sounds right. The real argument is `max_allocated_storage`: you set an upper limit, and RDS grows the storage up to it.

These are loud mistakes, the easy kind. `terraform validate` catches both in seconds, without touching AWS.

The cause is missing context: **the model doesn't know which provider version you run.** Your `.terraform.lock.hcl` file records it. Tell the model the version, and check arguments against the provider docs for that version.

## Answers from an older AWS

![A timeline of RDS for PostgreSQL support: version 13 reached the end of RDS standard support on 28 February 2026 and Extended Support charges began on 1 March 2026, while the AI's suggestion of engine_version 13 comes from older examples; the configuration is valid Terraform, but a database on that version now costs more](./images/why-ai-gets-it-wrong-outdated-version.svg)

An outdated answer doesn't always fail. Ask an AI tool for a PostgreSQL database on RDS, and it often suggests a version that was current in its training data, such as `engine_version = "13"`.

That configuration is valid Terraform: it passes `terraform validate` and plans cleanly. But AWS's [RDS for PostgreSQL release calendar](https://docs.aws.amazon.com/AmazonRDS/latest/PostgreSQLReleaseNotes/postgresql-release-calendar.html) shows that PostgreSQL 13 reached the end of RDS standard support on 28 February 2026. After that date, a database on version 13 runs under [RDS Extended Support](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/extended-support.html), which keeps an old major version supported for an extra charge. The calendar shows those charges starting on 1 March 2026.

Read the figure from left to right. The model's knowledge stops at its training cutoff, but AWS keeps moving: new engine versions, new instance types, end-of-support dates, and changed defaults. Advice that was good two years ago can cost money today. This is a quiet mistake: nothing fails, and you find out from the bill.

Check version questions against AWS, not against the model. For RDS, the AWS CLI lists each PostgreSQL major version with its support dates:

```bash
aws rds describe-db-major-engine-versions --engine postgres
```

Each major version in the output has a `SupportedEngineLifecycles` list with two entries: `open-source-rds-standard-support` and `open-source-rds-extended-support`, each with a start and end date. Before you accept an `engine_version` from an AI answer, find that version and check when its standard support ends.

## Valid but wrong: the quiet typo

![The AI's IAM policy for the webhook workers allows sqs:ReceiveMessages, with an extra s; terraform validate, plan, and apply all succeed, but the workers still get AccessDenied because the real action is sqs:ReceiveMessage; IAM Access Analyzer policy validation reports it as an invalid action](./images/why-ai-gets-it-wrong-quiet-typo.svg)

For the second request, you told the AI that the workers' role had lost `sqs:ReceiveMessage`. It wrote this policy for the role:

```hcl
resource "aws_iam_role_policy" "webhook_worker_sqs" {
  name = "webhook-worker-sqs"
  role = "webhook-worker"
  policy = jsonencode({
    Version = "2012-10-17"
    Statement = [{
      Effect   = "Allow"
      Action   = ["sqs:ReceiveMessages", "sqs:DeleteMessage"]
      Resource = "arn:aws:sqs:us-east-1:111122223333:stripe-webhooks"
    }]
  })
}
```

Look closely: `sqs:ReceiveMessages`, with an extra `s`. The real action is `sqs:ReceiveMessage`.

`terraform validate` prints `Success! The configuration is valid.` To Terraform, the action is just a string inside a JSON document. The plan looks normal, and the apply succeeds.

Read the figure from the left: every Terraform step passes, and the workers still get `AccessDenied`, because the policy still doesn't allow the real action. The queue keeps growing.

This is a quiet mistake, and quiet mistakes cost the most, because no step in your workflow reports them. You find out from the alarm. The only sign is in the IAM console, which marks the action as unrecognized in the role's [policy summary](https://docs.aws.amazon.com/IAM/latest/UserGuide/troubleshoot_policies.html), a page few people open after an apply.

The tool that catches it is IAM Access Analyzer's [policy validation](https://docs.aws.amazon.com/IAM/latest/UserGuide/access-analyzer-policy-validation.html). It checks a policy against IAM's grammar and the real list of actions. For a misspelled action, its [`INVALID_ACTION` check](https://docs.aws.amazon.com/IAM/latest/UserGuide/access-analyzer-reference-policy-checks.html) reports: "The action {{action}} does not exist. Did you mean {{valid_action}}?"

Save the policy document as `webhook-worker-sqs.json`, and run the check before you open the pull request. It only reads the policy you send and changes nothing in your account:

```bash
aws accessanalyzer validate-policy \
  --policy-type IDENTITY_POLICY \
  --policy-document file://webhook-worker-sqs.json
```

For this policy, the result is an `INVALID_ACTION` finding on `sqs:ReceiveMessages` that suggests `sqs:ReceiveMessage`. Fix the spelling, run the check again, and open the pull request when it reports no errors.

## Valid and dangerous: a change that replaces the database

![The terraform plan for storage_encrypted false to true on the payments database shows must be replaced, destroy and then create replacement, the comment forces replacement next to storage_encrypted, and Plan: 1 to add, 0 to change, 1 to destroy; the AI's answer never mentioned replacement](./images/why-ai-gets-it-wrong-forces-replacement.svg)

For the third request, the AI's answer was one line: add `storage_encrypted = true` to the database. That is correct Terraform, and `terraform validate` passes.

Now look at the plan for the existing, unencrypted database (shortened; the real plan also lists attributes that are only known after apply):

```text
  # aws_db_instance.payments must be replaced
-/+ resource "aws_db_instance" "payments" {
      ~ id                = "db-ABC" -> (known after apply)
      ~ storage_encrypted = false -> true # forces replacement
        # (6 unchanged attributes hidden)
    }

Plan: 1 to add, 0 to change, 1 to destroy.
```

Read the figure from the top. Three lines matter:

- **`must be replaced`** and **`-/+`**: Terraform will destroy the database and then create a new one.
- **`# forces replacement`** next to `storage_encrypted`: this one argument is the reason. In the AWS provider, changing `storage_encrypted` on an existing database forces a new one.
- **`1 to destroy`**: the summary line confirms it.

The new database would be empty. AWS's [RDS encryption guide](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/Overview.Encryption.html) describes safe ways to encrypt an existing database, such as a blue/green deployment.

The AI answered the question you asked ("how do I turn on encryption?"), not the one you needed ("how do I encrypt *this running* database?"). It can't see that the database already exists, or that it holds payment data.

The habit to build: **read every plan for `must be replaced`, `forces replacement`, and the destroy count.** Treat any replacement of a stateful resource, such as a database or a queue, as a stop sign.

> **Tip:** Don't rely on reading alone for the payments database. Add a `lifecycle` block with `prevent_destroy = true` to it. Then any plan that would destroy it, including this one, fails instead:
>
> ```text
> Error: Instance cannot be destroyed
>
> Resource aws_db_instance.payments has lifecycle.prevent_destroy set, but the
> plan calls for this resource to be destroyed.
> ```
>
> The tradeoff: when you really do need to replace the database, you have to remove the block first, in its own reviewed change.

## The fix that works too well

![Two policies that both fix the webhook workers' AccessDenied: the narrow one allows three SQS actions on the one stripe-webhooks queue; the broad one the AI suggested allows sqs:* on every resource, so the workers could also read, purge, or delete every queue in the account](./images/why-ai-gets-it-wrong-too-much-permission.svg)

One more pattern starts from the second request, and it is a security problem. Suppose the typo fix failed and you paste the `AccessDenied` error back into the chat. AI tools often reach for the broadest policy that makes the error go away. The two lines that matter in its answer:

```hcl
Action   = "sqs:*"
Resource = "*"
```

It works. The workers can receive messages again, and the queue drains. Terraform's checks pass and the error is gone, so it looks like a perfect fix, and nobody looks at the policy again.

Read the figure from left to right. The narrow policy lets the workers receive, delete, and read the attributes of one queue. The broad one lets them do anything to every queue in the account, including purging or deleting queues that other services depend on. If a worker is ever compromised, the attacker gets the same reach.

The rule is the one you already apply to people: **least privilege.** Give the workers only the actions they need, on the one queue they use:

```hcl
Action = [
  "sqs:ReceiveMessage",
  "sqs:DeleteMessage",
  "sqs:GetQueueAttributes",
]
Resource = "arn:aws:sqs:us-east-1:111122223333:stripe-webhooks"
```

When an AI fix contains `*` in `Action` or `Resource`, treat it as a draft, not a fix.

## Check before it reaches a pull request

![Five checks in order before AI-written Terraform reaches a pull request: tell the AI your provider version, run terraform fmt and validate, read the plan for replacements and destroys, validate IAM policies with Access Analyzer and check for wildcards, and check versions and defaults against AWS documentation; each check catches a different kind of mistake from this chapter](./images/why-ai-gets-it-wrong-checks-before-pr.svg)

Each mistake in this chapter has a check that catches it. Read the figure from top to bottom, and run the checks in this order:

1. **Tell the AI your provider version** and the existing resources it is changing. This prevents many loud and dangerous mistakes before they are written. [Chapter 3](./00-toc.md) (coming soon) covers this.
2. **Run `terraform fmt` and `terraform validate`.** Validate catches removed and invented arguments.
3. **Read the plan.** Look for `must be replaced`, `forces replacement`, and the destroy count. This catches dangerous changes.
4. **Validate IAM policies with Access Analyzer, and look for `*`.** This catches misspelled actions and over-broad permissions.
5. **Check versions and defaults against AWS documentation.** This catches answers from an older AWS.

None of these checks needs a new tool: Terraform, the AWS CLI, and the AWS docs cover them all. They are the checks you would run on a teammate's pull request. In Phase 2, you will add an AI reviewer to the pipeline to help with step 3, but a human still reads the plan.

## Summary

- AI mistakes in Terraform are loud (fail at `validate`), quiet (pass every Terraform check but don't work), or dangerous (valid, but destructive). Only the loud ones announce themselves.
- Models mix provider versions and invent arguments that sound right. Tell them your version, and let `terraform validate` catch the rest.
- AI answers about AWS reflect AWS at the model's training cutoff. Check versions and support dates against AWS documentation.
- Typos inside JSON policies pass every Terraform check. Validate policies with IAM Access Analyzer, and reject broad `*` fixes.
- Always read the plan. `must be replaced` on a database is a stop sign, no matter how confident the answer was.

**Next:** Chapter 3, "Give AI the right context" (coming soon, see the [Phase 1 contents](./00-toc.md)), shows how to turn a vague question into a request with the real plan, the error, your provider version, and the answer format you expect, so fewer of these mistakes get written in the first place.
