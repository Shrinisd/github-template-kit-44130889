# Prompt 02: Draft a follow-up email

**Task:** Write a polite follow-up email to a trainer about a pending submission.

## Weak prompt (before)
```
write an email to my trainer about my assignment
```

## Improved prompt (after)
```
ROLE: You are a student writing to a trainer.
TASK: Write a follow-up email asking whether my portfolio submission was received.
CONTEXT: I submitted my GitHub portfolio link 3 days ago and have had no reply. My name is [your name] and my batch is [your batch].
INSTRUCTIONS / CONSTRAINTS: Do not invent dates or details I have not given. Do not sound demanding.
FORMAT / AUDIENCE / TONE: A subject line plus a body under 100 words. Polite and professional.
```

## Scores (1 to 5)
| Tool | Version | Relevance | Format | Tone | Accuracy |
|------|---------|-----------|--------|------|----------|
| ChatGPT | before | 2 | 1 | 4 | – |
| ChatGPT | after | 4 | 3 | 5 | 5 |
| Gemini | before | 2 | 2 | 3 | 2 |
| Gemini | after | 5 | 5 | 5 | 5 |
| Claude | before | 2 | 3 | 4 | 2 |
| Claude | after | 4 | 3 | 5 | 5 |
| Copilot | before | 2 | 3 | 4 | 3 |
| Copilot | after | 4 | 3 | 5 | 5 |

**Measured result:** average score 2.6 before, 4.4 after.

Accuracy is not scored for ChatGPT 'before' because it wrote no email.

## Failure observed
Before: the weak prompt did not say what the email was about. ChatGPT only asked questions and wrote no email. Claude and Copilot guessed the topic (submission, extension or clarification), and Claude added a deadline I never mentioned. Gemini wrote a template full of empty brackets and signed it with my real name, which I had not given in the prompt.

After: Claude and ChatGPT left out the subject line. Copilot gave two options and a recommendation when I asked for one email, and it said it had prepared an Outlook draft, which I did not ask for. Only Gemini matched the requested format fully.

## Change made
I added a ROLE, the exact situation (portfolio link sent 3 days ago, no reply), a rule not to invent dates or details, a polite and not demanding tone, and a format of a subject line plus a body under 100 words.

## Result after change
Improved

## Honest conclusion
The average score rose from 2.6 to 4.4. All four improved emails were polite, under 100 words and invented nothing. The remaining problems were about format: missing subject lines and extra options. I still have to replace [your name] and [your batch] myself, and I should read the email before sending to check that it says what I actually mean.
