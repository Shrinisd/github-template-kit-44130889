# Prompt 01: Summarise an article

**Task:** Summarise a short article into key points for a busy reader.

## Weak prompt (before)
```
summarize this
```

## Improved prompt (after)
```
ROLE: You are an editor who writes summaries for busy managers.
TASK: Summarise the article below.
CONTEXT: The reader has 30 seconds and has not read the article.
INSTRUCTIONS / CONSTRAINTS: Use only facts from the article. Do not add outside information. Keep numbers and names exactly as written.
FORMAT / AUDIENCE / TONE: Exactly 5 bullet points, each under 20 words, in plain professional English.

ARTICLE:
```Riverside Library Extends Opening Hours After Student Petition

The Riverside Public Library will open until 10 p.m. on weekdays from 5 January, two hours later than its current 8 p.m. closing time. The change follows a petition signed by 1,240 local students who said they had nowhere quiet to study in the evenings.

Library director Meena Rao said the extra hours will cost about 18,000 dollars a year, paid from the town's education budget. Two part-time staff members will be hired to cover the evening shifts.

Weekend hours will not change. The library will stay open from 9 a.m. to 5 p.m. on Saturdays and will remain closed on Sundays. Rao said the library will review the new hours after six months and may extend them to weekends if enough people use the evening service.

Students can book study desks online. The library has 60 desks, and bookings open seven days ahead.
```
## Scores (1 to 5)
| Tool | Version | Relevance | Format | Tone | Accuracy |
|------|---------|-----------|--------|------|----------|
| ChatGPT | before | 1 | 1 | 3 | – |
| ChatGPT | after | 4 | 2 | 4 | 5 |
| Gemini | before | 1 | 1 | 4 | – |
| Gemini | after | 4 | 2 | 4 | 5 |
| Claude | before | 1 | 1 | 4 | – |
| Claude | after | 5 | 5 | 5 | 5 |
| Copilot | before | 1 | 1 | 3 | – |
| Copilot | after | 4 | 2 | 2 | 5 |

**Measured result:** average score 1.8 before, 3.9 after.

Accuracy is not scored for 'before' because no tool produced a summary. Averages use the scores that are filled in.

## Failure observed
Before: none of the four tools produced a summary. I sent "summarize this" without attaching the article, so all four asked me to paste the text. ChatGPT also guessed that I meant my "Household Energy Advisor" project from earlier chats, which I had not mentioned, so it used personal context I never gave.

After: only Claude followed "exactly 5 bullets". ChatGPT gave 7 bullets plus a takeaway. Copilot gave an intro, 6 bullets with emojis and a takeaway. Gemini gave an intro line and 3 bullets, two of them over 20 words. All summaries were accurate and nothing was invented.

## Change made
I rewrote the prompt with ROLE, TASK, CONTEXT, CONSTRAINTS and FORMAT. It said to use only facts from the article, to give exactly 5 bullets under 20 words each, and to write in plain professional English.

## Result after change
Improved

## Honest conclusion
The average score rose from 1.8 to 3.9. Part of that gap comes from my test: my first run had no article attached, so it shows what happens when context is missing and is not a fair comparison of two summaries. Even with the improved prompt, 3 of 4 tools broke the exact-5-bullets rule, so a clear format instruction is not always followed and I must check the output myself. No tool invented facts in this test.
