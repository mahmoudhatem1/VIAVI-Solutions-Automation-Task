# PrestaShop — POM + PyTest/BDD (pytest-bdd) + Allure

End‑to‑end test suite for the PrestaShop demo using a **Page Object Model (POM)**,
**PyTest** + **pytest‑bdd** (Gherkin), and **Allure** reports.

## Scenario covered
- Open PrestaShop demo and switch to live iframe
- Create an account (random email)
- Tick **exactly two** checkboxes:
  1) "I agree to the terms and conditions and the privacy policy"
  2) "Customer data privacy"
- Search for "notebook", open first product, **assert product image visible**
- Add to cart, go to cart/checkout, **assert product exists**

## Quick start (Windows)

```bash
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt

# Run tests (default headless=false search=notebook)
pytest -q

# Customize from CLI:
pytest -q --headless=true --search="notebook" --browser=chrome

# Generate Allure report:
pytest -q --alluredir=allure-results
# then serve it:
allure serve allure-results
```

## Project layout
```
pages/               # Page Objects
utils/               # helpers (rand email, waits)
tests/features/      # Gherkin feature(s)
tests/steps/         # Step definitions
conftest.py          # Fixtures (driver, options, CLI params)
pytest.ini           # PyTest config + markers + bdd options
```

## Notes
- Uses `webdriver-manager` to auto-manage ChromeDriver.
- Default browser is Chrome; you can extend fixtures to support Firefox/Edge.
- On failure, a screenshot is attached to Allure (if you run with --alluredir).
