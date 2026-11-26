# Automated Testing of Facebook Using Playwright

Academic Playwright and pytest project for Ajay Raj (UID 24BCS10755).

## Setup

```powershell
py -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
python -m playwright install chromium
```

## Run

```powershell
python -m pytest -v --html=reports/facebook_test_report.html --self-contained-html
```

The suite contains five read-only live Facebook checks and five deterministic local mock tests.
No real Facebook credentials are collected or submitted.
