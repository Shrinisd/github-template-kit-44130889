# Prompt 04: Classify a support email

**Task:** Label a customer email as complaint, query or feedback.

## Weak prompt (before)
```
what type of email is this: I was charged twice for the same order. Fix this today.
```

## Improved prompt (after)
```
ROLE: You are a customer-support triage assistant.
TASK: Classify the email below as exactly one of: complaint, query, feedback.
CONTEXT: Complaint = reports a problem and wants it fixed. Query = asks for information. Feedback = a suggestion or praise.
INSTRUCTIONS / CONSTRAINTS: Reply with ONE word only, in lower case. No explanation.
FORMAT / AUDIENCE / TONE: One word.

EMAIL:
I was charged twice for the same order. Fix this today.
```

## Scores (1 to 5)
| Tool | Version | Relevance | Format | Tone | Accuracy |
|------|---------|-----------|--------|------|----------|
| ChatGPT | before | 4 | 2 | 3 | 5 |
| ChatGPT | after | 5 | 5 | 5 | 5 |
| Gemini | before | 4 | 2 | 4 | 5 |
| Gemini | after | 5 | 4 | 5 | 5 |
| Claude | before | 4 | 2 | 4 | 5 |
| Claude | after | 5 | 5 | 5 | 5 |
| Copilot | before | 4 | 1 | 3 | 5 |
| Copilot | after | 5 | 5 | 5 | 5 |

**Measured result:** average score 3.6 before, 4.9 after.

## Failure observed
Before: all four tools correctly said "complaint" but wrapped it in explanations such as sub-type, urgency and advice. Copilot added emojis and a label, and ChatGPT offered to rewrite the email, which I did not ask for. Because the weak prompt gave no allowed labels, the answers cannot be compared automatically.

After: Claude, ChatGPT and Copilot replied with the single word "complaint". Gemini added a full stop ("complaint."), which breaks the "one word only" rule.

## Change made
I defined the three labels (complaint, query, feedback) and asked for ONE word, in lower case, with no explanation.

## Result after change
Improved

## Honest conclusion
The average score rose from 3.6 to 4.9, the biggest format gain of my four prompts, so short and clear label rules work well. But I tested only one clear-cut email, so this does not show how the tools handle sarcasm or mixed emails; the 10-email test in the score sheet will. Gemini's full stop shows that even one-word outputs need checking before they are used in a program.
