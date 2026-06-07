# Behave BDD Web QA Framework

> Python · Selenium · Behave · Jenkins · Allure Reports

---

## Project Structure

```
behave-bdd-framework/
├── config/
│   └── config.py              # Environment config (local/staging/ci)
├── features/
│   ├── locators/              # CSS/XPath selectors
│   ├── pages/                 # Page Object Model
│   ├── steps/                 # Gherkin step implementations
│   ├── environment.py         # Behave before/after hooks
│   ├── login.feature
│   ├── dropdown.feature
│   └── checkboxes.feature
├── utils/
│   ├── driver_factory.py      # Factory pattern — Chrome/Firefox/Edge
│   ├── base_page.py           # Reusable Selenium helpers
│   └── allure_helper.py       # Allure attachment utilities
├── tests/data/
│   └── test_data.py           # Centralised test data
├── .env                       # Environment variables
├── behave.ini                 # Behave configuration
├── requirements.txt           # Python dependencies
├── Jenkinsfile                # Jenkins declarative pipeline
└── .github/workflows/         # GitHub Actions pipeline
```

---

## Quick Start

### 1. Prerequisites
- Python 3.10+  →  https://python.org/downloads  (tick "Add to PATH")
- Google Chrome  →  https://google.com/chrome
- Java 11+  →  https://adoptium.net  (for Allure reports)

### 2. Create virtual environment
```cmd
python -m venv venv
venv\Scripts\activate.bat
```

### 3. Install dependencies
```cmd
pip install -r requirements.txt
```

### 4. Set PYTHONPATH (every new terminal)
```cmd
set PYTHONPATH=%cd%
```

### 5. Run tests
```cmd
behave --tags=@smoke --format=pretty --no-capture
```

### 6. Run all regression tests
```cmd
behave --tags=@regression --format=pretty --no-capture
```

### 7. Run with Allure report
```cmd
mkdir reports\allure-results
behave --format=allure_behave.formatter:AllureFormatter --outfile=reports\allure-results --format=pretty --no-capture
allure serve reports\allure-results
```

---

## Available Tags

| Tag | What runs |
|---|---|
| `@smoke` | Fast core tests |
| `@regression` | Full suite |
| `@login` | Login feature only |
| `@dropdown` | Dropdown feature only |
| `@checkboxes` | Checkbox feature only |
| `@positive` | Happy path only |
| `@negative` | Error scenarios only |

---

## Tech Stack

| Tool | Purpose |
|---|---|
| Python 3.10+ | Core language |
| Selenium 4.25 | Browser automation via built-in Selenium Manager |
| Behave | BDD/Gherkin test runner |
| Allure Reports | HTML test dashboards |
| Jenkins | CI/CD pipeline |
| GitHub Actions | Cloud CI |
