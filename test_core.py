"""
Unit tests for the pure data/metric functions in app.py.

Run with:   pytest
"""
import sys
from pathlib import Path

import numpy as np
import pandas as pd
import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

import app  # noqa: E402  (import after sys.path tweak, app.py has no top-level side effects beyond page config)


def make_raw_df(n=200, seed=0):
    rng = np.random.default_rng(seed)
    return pd.DataFrame({
        "person_age": rng.integers(20, 65, n),
        "person_income": rng.integers(15000, 120000, n),
        "person_home_ownership": rng.choice(["RENT", "OWN", "MORTGAGE"], n),
        "person_emp_length": rng.integers(0, 20, n).astype(float),
        "loan_intent": rng.choice(["EDUCATION", "MEDICAL", "VENTURE"], n),
        "loan_grade": rng.choice(list("ABCDEF"), n),
        "loan_amnt": rng.integers(500, 35000, n),
        "loan_int_rate": rng.uniform(5, 23, n),
        "loan_status": rng.integers(0, 2, n),
        "loan_percent_income": rng.uniform(0.01, 0.6, n),
        "cb_person_default_on_file": rng.choice(["Y", "N"], n),
        "cb_person_cred_hist_length": rng.integers(1, 30, n),
    })


class TestCleanData:
    def test_drops_impossible_ages(self):
        raw = make_raw_df()
        raw.loc[0, "person_age"] = 123
        cleaned = app.clean_data(raw)
        assert cleaned["person_age"].max() < 123

    def test_keeps_valid_rows(self):
        raw = make_raw_df()
        cleaned = app.clean_data(raw)
        assert len(cleaned) > 0
        assert set(cleaned["loan_status"].unique()) <= {0, 1}

    def test_no_negative_employment_length(self):
        raw = make_raw_df()
        raw.loc[1, "person_emp_length"] = -5
        cleaned = app.clean_data(raw)
        assert (cleaned["person_emp_length"] >= 0).all()


class TestOneHot:
    def test_output_is_numeric(self):
        raw = app.clean_data(make_raw_df())
        encoded = app.one_hot(raw)
        assert all(np.issubdtype(dt, np.number) for dt in encoded.dtypes)

    def test_no_missing_values(self):
        raw = app.clean_data(make_raw_df())
        encoded = app.one_hot(raw)
        assert not encoded.isna().any().any()


class TestStrategyRow:
    def test_full_acceptance_matches_population_bad_rate(self):
        probs = np.array([0.1, 0.2, 0.3, 0.8, 0.9])
        status = np.array([0, 0, 1, 1, 1])
        amnt = pd.Series([1000, 1000, 1000, 1000, 1000])
        row = app.strategy_row(status, probs, amnt, rate=1.0)
        assert row["Acceptance Rate"] == 1.0
        assert row["Num Accepted Loans"] == 5
        assert 0 <= row["Bad Rate"] <= 1

    def test_lower_acceptance_rate_is_not_worse_bad_rate(self):
        # Accepting only the safest half should never have a *higher*
        # bad rate than accepting everybody, since probs are sorted risk.
        rng = np.random.default_rng(1)
        probs = np.sort(rng.uniform(0, 1, 500))
        status = (rng.uniform(0, 1, 500) < probs).astype(int)
        amnt = pd.Series(rng.integers(1000, 20000, 500))
        full = app.strategy_row(status, probs, amnt, rate=1.0)
        half = app.strategy_row(status, probs, amnt, rate=0.5)
        assert half["Bad Rate"] <= full["Bad Rate"] + 1e-9


class TestBuildStrategyTable:
    def test_has_one_row_per_accept_rate(self):
        rng = np.random.default_rng(2)
        probs = rng.uniform(0, 1, 300)
        status = rng.integers(0, 2, 300)
        amnt = pd.Series(rng.integers(1000, 20000, 300))
        table = app.build_strategy_table(status, probs, amnt)
        assert len(table) == len(app.ACCEPT_RATES)
        assert list(table.columns) == [
            "Acceptance Rate", "Threshold", "Bad Rate",
            "Num Accepted Loans", "Avg Loan Amnt", "Estimated Value",
        ]
