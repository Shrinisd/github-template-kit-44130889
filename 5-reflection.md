# 5-Reflection

**Student:** Shrinivas H  
**Portfolio:** [github.com/Shrinisd/github-template-kit-44130889](https://github.com/Shrinisd/github-template-kit-44130889)  
**Module:** Generative AI Module — Individual Portfolio

This reflection covers the work across my portfolio folders: prompt templates, AI coding (invoice extractor), productivity samples, and the Household Energy Advisor mini-project.

---

## What AI did well

**1. Prompt engineering improvements were measurable.**  
In `1-prompt-templates/`, rewriting weak prompts with ROLE, TASK, CONTEXT, CONSTRAINTS and FORMAT raised average scores on every prompt (for example, prompt-01 went from 1.8 to 3.9). Claude especially followed structure when the instructions were explicit. Clear constraints reduced guessing and improved relevance and accuracy.

**2. AI produced usable starter code quickly.**  
For `2-ai-coding/`, Claude generated a working Streamlit app that created sample invoices, extracted fields with patterns, displayed results, and wrote to `log.md`. That gave me a runnable baseline instead of starting from a blank file. The five sample invoices processed correctly and the totals matched.

**3. Structured prompts kept the mini-project recommendations grounded.**  
In the Household Energy Advisor (`4-mini-project/`), the system prompt in `prompts/usage_analysis.txt` told the model to use only provided statistics, give exactly five recommendations, and never invent appliance ratings or savings figures. When the app passed real summary metrics to Groq (GPT-OSS 120B), the recommendations stayed practical and tied to the data rather than inventing numbers.

**4. Productivity drafts were useful starting points.**  
AI helped draft the project summary, outreach email, and presentation outline in `3-productivity/`. After I checked live URLs, test counts, and tech names against the actual project, the materials were ready for the portfolio with only light editing.

**5. Separation of concerns worked.**  
Keeping bill and what-if calculations in pure Python (`billing.py`) while using AI only for interpretation and recommendations reduced the risk of wrong financial numbers. Automated tests (14/14 passing) confirmed the non-AI parts stayed consistent.

---

## Where AI failed

**1. Format instructions were often ignored.**  
Even with “exactly 5 bullet points, each under 20 words,” three of four tools in prompt-01 still produced the wrong number of bullets or added intros and takeaways. A clear format rule is not a guarantee; output still needs checking.

**2. Weak or incomplete prompts caused wrong behaviour.**  
With only “summarize this” and no article attached, tools either asked for the text or pulled personal context from earlier chats (e.g. guessing my energy project). Missing context led to irrelevant or invented focus.

**3. Pattern-based extraction was brittle.**  
In the invoice extractor, the AI-generated code looked for specific total labels. When an invoice used “Grand Total” instead of the expected phrase, the total showed “Not found.” I found this by changing a sample email and re-running the app, then updated the search patterns to accept more common labels.

**4. AI is not a substitute for domain logic.**  
If bill amounts had been left to the language model, results could have varied run to run or drifted from the tariff rules. Relying on AI for money calculations would have been unsafe; keeping that in Python was necessary.

**5. Hallucination risk remains if prompts are soft.**  
Without the explicit “never invent missing data / appliance ratings / unsupported savings” rules, the energy advisor could have produced confident but unsupported claims. The guardrails in the prompt and the choice to calculate money in code were essential.

---

## What I learned

- **Prompt quality drives output quality.** Role, constraints, format, and “use only the given data” consistently improved results across tools.
- **Always verify.** Scores, screenshots, test logs, and manual checks matter more than trusting the first response.
- **Hybrid design is stronger.** Use AI for language and insight; use deterministic code for validation, metrics, and money.
- **Bugs hide in edge cases.** Changing one label in a sample invoice exposed a failure the happy path missed.
- **Responsible AI is practical, not abstract.** API keys in secrets, no invented numbers, and clear measured-vs-assumed language are concrete checks I can apply every time.

---

## What I will do differently

1. **Write the evaluation criteria before the prompt.** Define what “good” looks like (format, accuracy, length) so I can score outputs fairly instead of judging after the fact.
2. **Test with broken and edge inputs early.** Missing columns, alternate labels (“Grand Total”), empty files, and negative values should be in the first test set, not after the happy path works.
3. **Keep a short “verification checklist” for every AI deliverable.** For productivity samples: check URLs, numbers, and claims against source files. For code: run tests and at least one manual edge case.
4. **Prefer narrow, structured prompts for production features.** The energy-advisor prompt (exact five recommendations, no invented data) is a better template for real apps than open-ended “give me advice.”
5. **Document failures honestly.** Reporting that three tools still broke the five-bullet rule, and that the invoice total failed on “Grand Total,” is more useful than only showing successes.

---

## Links

| Resource | URL |
|----------|-----|
| Portfolio | https://github.com/Shrinisd/github-template-kit-44130889 |
| Live mini-project | https://household-energy-advisor-bysf2abvm2ytkeyw6gtqdt.streamlit.app/ |
| Project repository | https://github.com/Shrinisd/household-energy-advisor |
| Invoice extractor (AI coding) | https://invoice-extractor-889.streamlit.app |
