# Self-Healing Test Framework 🤖

> AI-powered Playwright framework that automatically detects broken selectors, heals them using Groq AI, and logs every fix with confidence scoring

![Python](https://img.shields.io/badge/Python-3.9+-blue?style=flat-square&logo=python)
![Playwright](https://img.shields.io/badge/Playwright-1.59-green?style=flat-square&logo=playwright)
![Groq](https://img.shields.io/badge/Groq-Llama3-orange?style=flat-square)
![pytest](https://img.shields.io/badge/pytest-9.0-blue?style=flat-square)
![GitHub Actions](https://img.shields.io/badge/GitHub_Actions-CI-black?style=flat-square&logo=github)

---

## The Problem This Solves

Every QA engineer knows this pain: a developer changes a button ID, a class name gets renamed, and suddenly 10 tests are broken. You spend hours manually finding and fixing each selector.

This framework fixes that automatically.

---

## What it does

Tests run on real websites with intentionally broken selectors. When a test fails:

1. Framework captures the full page DOM
2. Sends broken selector + DOM to Groq AI (Llama 3.3 70B)
3. AI finds the best matching element and rates confidence 1-10
4. If confidence >= 7 → auto-heals the selector and reruns
5. If confidence < 7 → flags for manual review
6. Every healing action is logged to `healing_log.json`

---

## Demo

**Test fails with broken selector:**
```
[WARNING] Selector failed: .products-link-broken
[INFO] Attempting AI healing...
```

**AI finds the correct selector:**
```
[AI] Suggests: text=Products (confidence: 9/10)
[REASON] Text-based selector is stable and matches products navigation link
```

**Auto-healed and logged:**
```
[HEALING LOG ENTRY]
Test      : test_navigate_to_products
Site      : automationexercise
Old       : .products-link-broken
New       : text=Products
Confidence: 9/10
Action    : auto_healed
Status    : passed
```

**healing_log.json — full audit trail:**
```json
[
  {
    "timestamp": "2026-05-09 16:30:00",
    "test_name": "test_login_saucedemo",
    "site": "saucedemo",
    "old_selector": "#login-button-broken",
    "new_selector": "input[type='submit']",
    "ai_confidence": 9,
    "action": "auto_healed",
    "rerun_status": "passed"
  },
  {
    "timestamp": "2026-05-09 16:31:00",
    "test_name": "test_navigate_to_products",
    "site": "automationexercise",
    "old_selector": ".products-link-broken",
    "new_selector": "text=Products",
    "ai_confidence": 9,
    "action": "auto_healed",
    "rerun_status": "passed"
  }
]
```

---

## Confidence Threshold System

| Confidence | Meaning | Action |
|---|---|---|
| 8 - 10 | AI is very sure | Auto heal + rerun |
| 7 | AI is fairly confident | Auto heal + rerun |
| 5 - 6 | AI is uncertain | Log as needs_review |
| 1 - 4 | AI is guessing | Log as failed_to_heal |

Threshold is configurable in `.env` — no code changes needed.

---

## Tech Stack

| Tool | Purpose |
|---|---|
| Python 3.9+ | Framework language |
| Playwright | Browser automation + test execution |
| Groq API (Llama 3.3 70B) | AI selector analysis — free tier |
| pytest | Test runner |
| GitHub Actions | CI pipeline — runs on every push |

---

## Test Sites

| Site | Tests |
|---|---|
| saucedemo.com | Login, Add to cart, Checkout |
| automationexercise.com | Navigate to products, Search product, Signup page |

---

## Project Structure

```
self-healing-framework/
├── framework/
│   ├── healer.py          # Core healing engine — heal_and_click, heal_and_fill
│   ├── ai_suggester.py    # Groq AI integration — get new selector + confidence
│   ├── logger.py          # Writes structured entries to healing_log.json
│   └── __init__.py
├── tests/
│   ├── test_saucedemo.py          # 3 tests on saucedemo.com
│   ├── test_automationexercise.py # 3 tests on automationexercise.com
│   └── __init__.py
├── .github/
│   └── workflows/
│       └── run_tests.yml  # GitHub Actions CI
├── config.py              # Confidence threshold + site config
├── pytest.ini             # pytest configuration
├── healing_log.json       # Auto-generated audit trail
├── requirements.txt
└── .env                   # API keys (not committed)
```

---

## How to Run Locally

### Prerequisites
- Python 3.9+
- Free Groq API key from [console.groq.com](https://console.groq.com)

### Setup

```bash
git clone https://github.com/Koushik2910/self-healing-framework.git
cd self-healing-framework

python -m venv venv
venv\Scripts\activate        # Windows
# source venv/bin/activate   # Mac/Linux

pip install -r requirements.txt
playwright install chromium
```

### Configure

Create `.env` file:
```
GROQ_API_KEY=your_groq_api_key_here
CONFIDENCE_THRESHOLD=7
```

### Run all tests

```bash
pytest tests/ -v -s
```

### Run specific site

```bash
pytest tests/test_saucedemo.py -v -s
pytest tests/test_automationexercise.py -v -s
```

### Run single test

```bash
pytest tests/test_saucedemo.py::test_login_saucedemo -v -s
```

---

## How It Works — Code

### heal_and_click
```python
def heal_and_click(page, selector, test_name, site, context=""):
    try:
        page.click(selector, timeout=5000)
        return True
    except TimeoutError:
        # Selector failed — get DOM and ask AI
        dom = get_dom_snippet(page)
        result = get_healed_selector(selector, dom, context)
        
        if should_auto_heal(result["confidence"]):
            page.click(result["new_selector"])
            log_healing(...)  # writes to healing_log.json
            return True
```

### AI Prompt
```
A test failed because this selector no longer works: {old_selector}
Context: {context}
Here is the page HTML: {dom_snippet}

Find the best matching element and return:
{
  "new_selector": "...",
  "confidence": 8,
  "reason": "..."
}
```

---

## How This Connects to AI Test Case Generator

This framework is **Part 2** of an end-to-end AI QA pipeline:

**[Project 1 — AI Test Case Generator](https://github.com/Koushik2910/ai-test-generator)**
generates structured test cases from user stories including Playwright locator hints.

**This project — Self-Healing Framework**
keeps those generated tests alive when the UI changes. Selectors that break get automatically healed, so the test suite stays green without manual intervention.

Together they form a complete AI-powered QA workflow:
> User story → AI generates tests → tests run → selectors break → AI heals them → tests pass again

---

## Related Projects

| Project | What it does |
|---|---|
| [AI Test Case Generator](https://github.com/Koushik2910/ai-test-generator) | Generates Playwright tests from user stories |
| [QA MCP Server](https://github.com/Koushik2910/qa-mcp-server) | Connects GitHub Issues to Jira with AI test plans |
| [Bug Triage Agent](https://github.com/Koushik2910/bug-triage-agent) | Auto-classifies bugs and creates Jira tickets |

---

## What's Next

- [ ] Auto-update test file with healed selector permanently
- [ ] HTML report showing before/after healing for each test
- [ ] Slack notification when critical test is healed
- [ ] Support for more frameworks — Cypress, Selenium
- [ ] Healing dashboard showing trends over time

---

## Connect

**Koushik** — Senior QA Engineer → AI Quality Engineer

- GitHub: [@Koushik2910](https://github.com/Koushik2910)
- LinkedIn: [linkedin.com/in/saikoushikgattu](https://www.linkedin.com/in/saikoushikgattu)

---

*Built with Playwright + Groq + pytest · Free to use and extend*
