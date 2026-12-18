# Prompt 05: Slide outline

**Task:** Create a 5-slide outline for a short presentation.

## Weak prompt (before)
```
make slides about AI in education
```

## Improved prompt (after)
```
ROLE: You are a presentation coach for college students.
TASK: Create a 5-slide outline for a 3-minute talk on how students can use AI responsibly for studying.
CONTEXT: The audience is first-year management students who already use AI tools but have not thought about risks.
INSTRUCTIONS / CONSTRAINTS: Do not invent statistics. Include at least one risk (such as hallucination) and one way to check it.
FORMAT / AUDIENCE / TONE: For each slide give a title and 3 short bullets. Simple, friendly English.
```

## Scores (1 to 5)
<!--
How to score each deck (1 = very poor, 5 = excellent):
Relevance: did it do what the prompt asked?
Format: exactly 5 slides, each with a title and 3 short bullets? (the weak prompt asked for no format, so judge it against the same layout)
Tone: simple, friendly English?
Accuracy: no invented statistics or false claims? Does it include a risk and a way to check it?
-->
| Tool | Version | Relevance | Format | Tone | Accuracy |
|------|---------|-----------|--------|------|----------|
| ChatGPT | before | 3.5 | 3 | 4.3 | 4 |
| ChatGPT | after | 4.8 | 4.8 | 4.8 | 4.9 |
| Gemini | before | 3.5 | 3 | 4 | 4.2 |
| Gemini | after | 4.7 | 4.9 | 4.7 | 4.9 |
| Claude | before | 4 | 3.5 | 3.8 | 4.3 |
| Claude | after | 4.9 | 5 | 4.8 | 5 |
| Copilot | before | 3.7 | 3.5 | 3.6 | 4.3 |
| Copilot | after | 4.9 | 5 | 4.9 | 5 |

**Measured result:** average score ___ before, ___ after.
<!-- Average = add up the 16 scores for that version, then divide by 16 (if you skip a cell, divide by the number of scores you filled in). -->

## Failure observed
<!--
Before: how many slides did each weak deck have? Did any invent numbers, skip the risks, or use long paragraphs?
After: did every tool give 5 slides, 3 bullets each, a risk and a way to check it, and no made-up statistics? Name the tool that failed and how.
-->
Before:

After:

## Change made
I rewrote the prompt with ROLE, TASK, CONTEXT, CONSTRAINTS and FORMAT. It asked for exactly 5 slides with a title and 3 short bullets each, at least one risk with a way to check it, no invented statistics, and simple, friendly English.

## Result after change
<!-- Keep one and delete the others: Improved / No change / Worse -->
Improved

## Honest conclusion
<!-- 2 to 3 sentences. Say how much the scores changed, what still did not work, and what you would check before presenting the deck. -->
