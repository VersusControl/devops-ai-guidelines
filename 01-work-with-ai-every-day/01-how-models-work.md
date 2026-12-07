# 1. How models work

*A model only knows what is inside one request. Learn what goes into that request, and most of AI's strange behavior stops being strange.*

The webhook queue on the payment platform keeps growing. You paste the CloudWatch logs from the webhook workers into an AI chat and ask why. The answer blames the database. You ask the same question again in a new chat, and this time it blames Stripe. Then you paste the full log export, and the answer misses an `AccessDenied` error that you can find in seconds with a search.

None of this is bad luck. It follows from how a *large language model* (LLM) works. This chapter explains that in plain terms: what the model does, how it reads your text, what it can see, and why its answers change. By the end, you will know why each of those three answers went wrong, and what to send instead.

## What a model actually does

![A model writes one token at a time: your request goes in, the model scores every possible next token, one is picked and added to the text, and the loop repeats until the answer is done](./images/how-models-work-next-token.svg)

A language model does one thing: it predicts the next piece of text. These pieces are called tokens, and the next section explains them.

Read the figure from the left. Your request goes in. The model scores every possible next token, one is picked, and it is added to the end of the text. Then the loop goes back: the model runs again on the longer text to pick the token after that. It repeats this until the answer is complete. A 300-word answer is a few hundred trips around this loop.

This has two consequences for your daily work:

- **The model writes what is likely, not what is checked.** It has no step where it runs `terraform validate` or looks up the AWS docs. A fluent answer and a correct answer look the same to it.
- **Everything depends on the input.** Besides what it learned in training, the model works only from the text in your request.

## Tokens: how the model reads text

![The opening question and a webhook worker log line split into tokens: the 33-character question becomes 7 tokens, while the 142-character log line becomes 50 tokens because timestamps, IDs, and ARNs break into many small pieces](./images/how-models-work-tokens.svg)

A model doesn't read letters or words. It reads *tokens*: small pieces of text, often a word or part of a word. A *tokenizer* splits your text into tokens before the model sees it.

OpenAI's [rule of thumb](https://help.openai.com/en/articles/4936856-what-are-tokens-and-how-to-count-them) for English is that one token is about 4 characters. Infrastructure text packs fewer characters into each token. The figure shows a real split from OpenAI's `o200k_base` tokenizer:

| Text | Characters | Tokens | Characters per token |
|---|---|---|---|
| `Why is the webhook queue growing?` | 33 | 7 | 4.7 |
| A webhook worker log line with a timestamp, pod name, and SQS ARN | 142 | 50 | 2.8 |

Timestamps, pod names, account IDs, and ARNs break into many small tokens. So logs, JSON, and Terraform plans use more tokens than plain sentences of the same length. Other models use other tokenizers, so exact counts differ, but the pattern holds. You can try it yourself on OpenAI's [tokenizer page](https://platform.openai.com/tokenizer).

Tokens matter for two reasons: you pay per token when you call a model's API, and tokens fill up the context window.

## The context window: everything the model can see

![The context window as one box holding the tool's instructions, the conversation so far, files and logs you pasted, your question, and room for the answer; a long log export that doesn't fit is cut off outside the box](./images/how-models-work-context-window.svg)

The *context window* is the maximum number of tokens a model can work with in one request. Anthropic's [documentation](https://platform.claude.com/docs/en/build-with-claude/context-windows) defines it as all the text the model can reference when it writes a response, including the response itself.

Read the figure from the top. Everything shares the same box:

- the instructions the AI tool adds for you,
- the conversation so far,
- the files and logs you pasted,
- your question,
- and room for the answer.

Context windows are large today. Many current models accept hundreds of thousands of tokens, and some accept a million. But they are still finite. When a conversation or a log export doesn't fit, the AI tool has to drop something, often the oldest part of the conversation, or it refuses the request. Your tool's documentation says which.

A useful habit: **start a new conversation for each new task.** A long chat about yesterday's IAM policy still takes up space when you ask about today's queue. It also still steers the answers.

## What the model doesn't know

![Three areas: what the model learned in training, fixed at its training cutoff; what you send in this request; and what it can't see at all, such as your AWS account, your Terraform state, live CloudWatch metrics, and today's incident](./images/how-models-work-what-it-knows.svg)

A model knows two kinds of things, and only two.

1. **What it learned in training.** This knowledge stops at a *training cutoff*: the date of the newest data the model was trained on. Anthropic, for example, lists the cutoff for each model on its [models page](https://platform.claude.com/docs/en/models/overview). A newer Terraform provider argument or a recent AWS feature may not be there at all.
2. **What you send in this request.** The model has no memory between requests. Chat tools only look like they remember: they send the earlier messages again with each new question.

Everything else is out of reach. Read the figure from the right: the model can't see your AWS account, your Terraform state, your live CloudWatch metrics, or today's incident, unless you put that information into the request. AI tools that seem to "see" your systems do exactly that for you: they read files or call tools, and add the results to the context. You will build that in Phase 3.

That explains the first answer from the opening. When the model blamed the database for the growing queue, it wasn't checking your database. It was guessing from what a growing queue usually means.

## Why the same question gets different answers

![For the next token after instance_class = "db., the model scores options such as t3.medium, t3.large, and r6g.large; at a low temperature the top option is almost always picked, and at a high temperature lower-scored options are picked more often](./images/how-models-work-temperature.svg)

At each step, the model gives every possible next token a probability, and one token is picked from those options. The pick isn't always the top one. That is why two runs of the same question can go different ways.

Read the figure's example. After `instance_class = "db.`, the model might score `t3.medium` highest, `t3.large` lower, and `r6g.large` lower still. The numbers in the figure are illustrative, not measured.

That explains the second answer from the opening. One different pick early in an answer, such as "Stripe" instead of "database", sends the rest of the answer in a different direction. Neither answer came from your data. Both were guesses, and the next section shows the real cause was something else.

A setting called *temperature* controls how much randomness goes into the pick:

- **Low temperature:** the model almost always takes the most likely token. Answers are more predictable.
- **High temperature:** less likely tokens are picked more often. Answers are more varied.

Chat tools usually choose this setting for you, and some don't expose it. You will set it yourself when you call a model from a pipeline in Phase 2. For now, the lesson is simpler: **one answer is one sample.** If an answer matters, check it against real data, not against a second AI answer.

## Long inputs: where the important part gets lost

![On the left, a full 3,000-line log export where the one AccessDenied error sits in the middle of thousands of routine lines; on the right, a filtered log of 40 lines from one worker in the five minutes before the alarm, with the error easy to find](./images/how-models-work-long-input.svg)

A bigger context window doesn't mean the model reads everything equally well. Researchers found that models often do best when the important information is at the beginning or end of a long input, and worse when it sits in the middle ([Liu et al., "Lost in the Middle"](https://arxiv.org/abs/2307.03172)).

That explains the third answer from the opening. Here is what happened, and how to fix it.

**What went wrong:** the full CloudWatch export from all webhook workers was about 3,000 lines. The one line that mattered, an `AccessDenied` error from `ReceiveMessage` on the SQS queue, sat in the middle of thousands of routine "message processed" lines. The model missed it and wrote a confident answer about something else.

**The fix:** filter before you paste. Read the figure from left to right. Keep one worker, the five minutes before the alarm, and errors and warnings only. That leaves about 40 lines, and the `AccessDenied` error is easy to see. Put the question after the logs. Anthropic's [long-context tips](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices#long-context-prompting) report that a question at the end can improve answers by up to 30 percent in their tests. Then say what you already know: "The queue started growing at 14:02. Here are the worker errors from 13:57 to 14:02."

With that input, the answer points at the worker's IAM role, which lost its `sqs:ReceiveMessage` permission in the last Terraform change. You can check that cause in minutes: read the IAM diff in the last pull request.

## Everything you paste is sent

![Text you paste travels from your laptop through the AI tool to the model provider; secrets, customer data, and card data are removed before sending, and only redacted text leaves your machine](./images/how-models-work-what-you-send.svg)

Every token in your request leaves your machine and goes to the model provider. That includes everything hidden inside a log export or a plan: Stripe keys in an environment dump, customer emails in an error message, or account IDs in ARNs.

Read the figure from left to right. *Redaction* means removing or masking sensitive values, and it has to happen before the text reaches the AI tool. Once the text is sent, you can't take it back. For the payment platform, follow three rules:

- **Never paste** Stripe secret keys, AWS credentials, customer data, or card data.
- **Filter first.** The same filtering that makes answers better (one worker, five minutes, errors only) also sends less sensitive data.
- **Follow your company's AI policy** on which tools and providers are allowed.

[Chapter 5](./00-toc.md) (coming soon) covers this in depth.

## Summary

- A model predicts the next token, over and over. It writes what is likely, not what is checked.
- Tokens are how the model reads text. Logs and plans use more tokens than plain sentences of the same length.
- The context window holds everything for one request, including the answer. The model knows its training data and your request, and nothing else.
- Answers vary because each token is picked from several options. Treat one answer as one sample, and check it against real data.
- Filter long inputs before you paste them. You get better answers and send less sensitive data.

**Next:** Chapter 2, "Why AI gets infrastructure wrong" (coming soon, see the [Phase 1 contents](./00-toc.md)), shows how to spot made-up Terraform arguments and outdated AWS answers before they reach a pull request.
