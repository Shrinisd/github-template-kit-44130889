# Prompt 03: Write a Python function

**Task:** Get working Python code that reads an invoice number from email text.

## Weak prompt (before)
```
write python code to find invoice number
```

## Improved prompt (after)
```
ROLE: You are a senior Python developer helping a beginner.
TASK: Write a Python function get_invoice_number(text) that returns the invoice number from an email body.
CONTEXT: The email contains a line such as "Invoice Number: CN-1001". If there is no such line, the function must return "Not found".
INSTRUCTIONS / CONSTRAINTS: Use only the standard library (re). Handle upper and lower case. Add 3 simple test cases, including one with no invoice number.
FORMAT / AUDIENCE / TONE: One code block, then a 2-sentence explanation of how it works.
```

## Scores (1 to 5)
| Tool | Version | Relevance | Format | Tone | Accuracy |
|------|---------|-----------|--------|------|----------|
| ChatGPT | before | 4 | 3 | 4 | 4 |
| ChatGPT | after | 5 | 4 | 4 | 3 |
| Gemini | before | 4 | 3 | 4 | 4 |
| Gemini | after | 5 | 5 | 5 | 5 |
| Claude | before | 4 | 3 | 4 | 4 |
| Claude | after | 5 | 5 | 5 | 5 |
| Copilot | before | 4 | 3 | 4 | 4 |
| Copilot | after | 5 | 4 | 5 | 5 |

**Measured result:** average score 3.8 before, 4.7 after.

I ran the improved code myself to check the accuracy scores. ChatGPT's code was pasted into my notes with its line breaks lost, so I judged its logic only.

## Failure observed
Before: the weak prompt gave working but over-built answers, with long regex patterns, extra PDF or OCR advice and no test cases. Claude and Gemini returned None instead of a "Not found" message.

After: Claude, Gemini and Copilot passed their own tests. ChatGPT's first test has a bug: its pattern (\S+) also captures the full stop, so "Invoice Number: CN-1001. Please process it." returns "CN-1001." while its own comment says "CN-1001". I confirmed this by running the code.

## Change made
I asked for a function called get_invoice_number(text), a "Not found" return value, only the re module, case-insensitive matching, 3 test cases including one with no invoice number, and one code block followed by a 2-sentence explanation.

## Result after change
Improved

## Honest conclusion
The average score rose from 3.8 to 4.7. The improved prompt gave shorter code with tests, but tests written by the AI can still hide bugs: ChatGPT's comment said the output was CN-1001 while the real output was "CN-1001.". I need to run AI code myself and not trust its comments. The patterns from Gemini and Copilot only match when "Invoice Number:" starts its own line, so they would miss a mention in the middle of a sentence.
