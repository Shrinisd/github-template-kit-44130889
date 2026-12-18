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

**Measured result:** average score 3.8 before, 4.9 after.

*(Calculated from the 16 scores for each version: 60.2 ÷ 16 = 3.76 → 3.8 before, and 78.0 ÷ 16 = 4.875 → 4.9 after.)*

## Failure observed
Before: because the weak prompt had no structure or constraints, all four tools scored lower in Format (3.0–3.5) and Relevance (3.5–4.0), producing generic outlines that did not match the requested 5-slide, 3-bullet layout or specifically address responsible AI use.

After: all four tools improved sharply across every category. Claude and Copilot hit 5.0 on both Format and Accuracy, while ChatGPT and Gemini had minor deductions in Relevance (4.8 and 4.7) and Format (4.8 and 4.9), and slight tone adjustments remained across the tools (4.7–4.9).

## Change made
I rewrote the prompt with ROLE, TASK, CONTEXT, CONSTRAINTS and FORMAT. It asked for exactly 5 slides with a title and 3 short bullets each, at least one risk with a way to check it, no invented statistics, and simple, friendly English.

## Result after change
Improved

## Honest conclusion
The average score rose from 3.8 to 4.9, with the biggest improvement in Format (from 3.25 to 4.93) and Relevance (from 3.68 to 4.83). Even with near-perfect scores, minor deductions in Relevance, Format, and Tone show that slight tweaks are still needed. Before presenting the deck, I would double-check that every slide fits within a 3-minute talk and that the suggested risk-checking method is practical for first-year students.