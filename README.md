# My AI Portfolio

**Name:** Shrinivas H  
**Course:** T.I.M.E. Generative AI Module  
**Batch / Year:** Electronics and Communication Engineering  
**GitHub:** [Shrinisd](https://github.com/Shrinisd)  
**Portfolio repo:** [github-template-kit-44130889](https://github.com/Shrinisd/github-template-kit-44130889)

---

## About me

I am an Electronics and Communication Engineering student exploring practical uses of generative AI. In this module I focused on prompt design, verifying AI output, building small working tools with Streamlit, and applying responsible-AI checks (no invented data, secrets outside code, deterministic calculations for money).

---

## Skills I learned

- Prompt engineering (ROLE · TASK · CONTEXT · CONSTRAINTS · FORMAT)
- Comparing AI tools (ChatGPT, Claude, Gemini, Copilot) with scored before/after tests
- Building and deploying Streamlit apps
- Data analysis with Python and Pandas
- Using the Groq API (GPT-OSS 120B) for grounded recommendations
- Finding and fixing bugs in AI-generated code
- Automated testing with `unittest`
- Responsible AI practices (API keys in secrets, no hallucinated numbers, measured vs assumed)

---

## Live demos

| Project | Live link |
|---------|-----------|
| **Household Energy Advisor** (mini-project) | [Open app](https://household-energy-advisor-bysf2abvm2ytkeyw6gtqdt.streamlit.app/) |
| **Invoice Extractor** (AI coding) | [Open app](https://invoice-extractor-889.streamlit.app) |

**Project source (Energy Advisor):** [github.com/Shrinisd/household-energy-advisor](https://github.com/Shrinisd/household-energy-advisor)

---

## My work

| Day | Folder | What is inside |
|-----|--------|----------------|
| 2 | [1-prompt-templates](1-prompt-templates/) | 5 improved prompts (weak → improved), scores per tool, scoresheet with overall best tool (Claude) |
| 3–4 | [2-ai-coding](2-ai-coding/) | Streamlit invoice extractor written with AI help; bug found (“Grand Total” not matched) and fixed; live demo + `log.md` |
| 4 | [3-productivity](3-productivity/) | Project presentation (PDF + PPTX), README with live app link and verification notes |
| 5 | [4-mini-project](4-mini-project/household-energy-advisor/) | Full Household Energy Advisor: CSV analysis, bill calculator, Groq recommendations, 14/14 tests, responsible-AI rules |
| 5 | [5-reflection.md](5-reflection.md) | What AI did well, where it failed, what I learned, what I will do differently |

---

## Portfolio structure

```text
github-template-kit-44130889/
├── README.md                 ← you are here
├── 1-prompt-templates/
│   ├── prompt-01.md … prompt-05.md
│   └── scoresheet.md
├── 2-ai-coding/
│   ├── app.py
│   ├── log.md
│   ├── sample_invoices/
│   └── screenshots/
├── 3-productivity/
│   ├── Household_Energy_Advisor_Presentation.pdf
│   ├── …Presentation.pptx
│   └── README.md
├── 4-mini-project/
│   └── household-energy-advisor/
│       ├── app.py, analysis.py, billing.py, ai_advisor.py
│       ├── prompts/, data/, tests, test-log.md
│       └── README.md
└── 5-reflection.md
```

---

## Quick highlights

- **Prompt scores improved** on all 5 prompts after adding structure (e.g. prompt-01: 1.8 → 3.9).
- **Overall best tool** on the scoresheet: **Claude** (top or tied most often).
- **AI coding:** Invoice extractor live; fixed a pattern bug when the total label was “Grand Total”.
- **Mini-project:** Working Streamlit app + 14 automated tests all passing; bills calculated in Python, not by the LLM.
- **Reflection:** Honest notes on format failures, missing context, and the need to always verify AI output.

---

## Submission checklist

- [x] Working individual AI mini-project (live demo)
- [x] Tested with multiple inputs; tests documented
- [x] One improvement + re-test documented (invoice total labels; prompt rewrites)
- [x] README with name, course, skills, and folder links
- [x] Five prompt templates with before/after and results
- [x] One AI coding fix with explanation
- [x] Productivity samples (presentation + supporting notes)
- [x] Mini-project evidence in the repository
- [x] Reflection note complete
