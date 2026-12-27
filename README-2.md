# Credit Risk Dashboard

A Streamlit dashboard for credit risk analysis: data exploration, model comparison,
loan acceptance strategy, single/batch loan scoring, portfolio analytics, and a
built-in AI chatbot. Available in English, French and Arabic.

By Mohamed AOUEL.

## Features

- **Data** — upload your own CSV or use the bundled dataset; automatic cleaning
  (impossible ages, impossible employment lengths, missing interest rates).
- **Model comparison** — logistic regression vs. a gradient-boosted tree
  (`HistGradientBoostingClassifier`), with ROC curves, confusion matrices and
  permutation feature importance.
- **Acceptance strategy** — an acceptance-rate table (expected bad rate,
  accepted volume, estimated portfolio value) across 20 acceptance thresholds.
- **Score a loan** — score a single application interactively, or upload a CSV
  to score a batch of loans at once.
- **Analytics** — stress testing and a fairness check by age group.
- **AI Chatbot** — ask questions about the dataset/results; uses the Anthropic
  API when a key is configured, and falls back to simple rule-based answers
  otherwise.
- **Animated intro & onboarding guide** — a short rotating-globe intro on load,
  and a small animated assistant that points at the sidebar toggle if a first-time
  visitor collapses it.
- Light/dark aware, mobile-responsive layout with optional cursor/visual effects
  (toggle in the sidebar).

## Project structure

```
app.py                      Main Streamlit app (pages, charts, chatbot)
intro.py                    Opening animation (rotating globe + loading bar)
credit_risk_dataset.csv     Bundled sample dataset
requirements.txt            Runtime dependencies
requirements-dev.txt        Runtime + test dependencies
tests/test_core.py          Unit tests for the data-cleaning and scoring logic
.streamlit/config.toml      Streamlit theme configuration
.streamlit/secrets.toml.example   Template for your own API key (not committed)
manifest.json, icon-*.png   Progressive Web App metadata
```

## Running locally

```bash
pip install -r requirements.txt
streamlit run app.py
```

The app opens at `http://localhost:8501`.

### Enabling the AI chatbot

The chatbot tab works out of the box with simple rule-based answers. To use the
full Anthropic-powered assistant:

1. Get an API key at [console.anthropic.com](https://console.anthropic.com)
   (Settings → API Keys).
2. Copy `.streamlit/secrets.toml.example` to `.streamlit/secrets.toml` and paste
   your key in. This file is already excluded from git via `.gitignore` — never
   commit a real key.
3. Restart the app.

On Streamlit Community Cloud, add the same key under
**App settings → Secrets** instead of uploading a `secrets.toml` file.

## Running the tests

```bash
pip install -r requirements-dev.txt
pytest
```

The tests cover the pure data/metric functions (`clean_data`, `one_hot`,
`strategy_row`, `build_strategy_table`) with synthetic data, independent of the
bundled CSV, so they stay meaningful if the dataset changes.

## Deploying

This app deploys as-is to [Streamlit Community Cloud](https://streamlit.io/cloud):
point it at `app.py` on your default branch, add your Anthropic key under
**Secrets** if you want the full chatbot, and it will rebuild automatically
on every push.

## Dataset

The bundled `credit_risk_dataset.csv` is a public credit-risk dataset (loan
applications with demographic, employment and loan details, plus a default
flag). You can replace it with your own file of the same shape from the
sidebar, without changing any code.

## Limitations

- The bundled dataset and trained models are for demonstration/educational
  purposes, not production lending decisions.
- The chatbot's rule-based fallback is intentionally simple; the Anthropic-backed
  mode gives richer answers but requires your own API key and usage is billed
  to your Anthropic account.
- Model training re-runs (and is cached) per session; very large uploaded CSVs
  will take longer on first load.

## License

Add a license of your choice here (for example MIT) if you want others to be
able to reuse this code freely.
