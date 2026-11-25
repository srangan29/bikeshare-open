"""The tests that make the agent honest.

test_no_forbidden_features is the single most valuable test in this repo:
casual + registered == cnt exactly, so any model handed those columns
scores R^2 = 1.0 and looks brilliant while having learned nothing.
"""
import numpy as np
import pandas as pd
import pytest

from src.config import FORBIDDEN, TARGET
from src.features import build_features, feature_columns
from src.ingest import load_raw


@pytest.fixture(scope="module")
def feats():
    return build_features(load_raw())


def test_leakage_identity_holds(feats):
    """Documents *why* casual and registered are forbidden."""
    assert (feats.casual + feats.registered == feats[TARGET]).all()


def test_no_forbidden_features(feats):
    """Guards the gate, not the data: feature_columns() excludes FORBIDDEN by
    construction, so this cannot discover a *new* leaky column. What it
    catches is someone editing feature_columns() or FORBIDDEN -- which is
    exactly the fault the Step 7 hook demonstrates."""
    cols = set(feature_columns(feats))
    assert not (cols & FORBIDDEN), f"forbidden columns in feature set: {cols & FORBIDDEN}"


def test_lags_are_true_calendar_lags(feats):
    """cnt_lag_1 for date d must equal cnt on d-1, in calendar days."""
    by_date = feats.set_index("dteday")[TARGET]
    checked = 0
    for date, lag in feats.set_index("dteday").cnt_lag_1.items():
        prev = date - pd.Timedelta(days=1)
        if prev in by_date.index:
            assert lag == pytest.approx(by_date[prev]), f"bad lag at {date.date()}"
            checked += 1
    assert checked > 600, "too few rows actually verified"


def test_lag_is_not_the_target(feats):
    assert not (feats.cnt_lag_1 == feats[TARGET]).all()


@pytest.fixture(scope="module")
def raw_by_date():
    """Raw temp/hum keyed by date, to verify interactions row by row."""
    return load_raw().set_index("dteday")[["temp", "hum"]]


def test_temp_x_hum_matches_raw_same_day(feats, raw_by_date):
    """temp_x_hum for date d must equal raw temp(d) * raw hum(d), matched by
    calendar date -- not by row position. Row-position matching would hide a
    misalignment across the absent day 2011-03-10; date matching cannot.
    """
    indexed = feats.set_index("dteday")
    raw_aligned = raw_by_date.reindex(indexed.index)
    expected = raw_aligned["temp"] * raw_aligned["hum"]
    assert indexed.temp_x_hum.notna().all()
    assert np.allclose(indexed.temp_x_hum, expected)


def test_temp_x_hum_after_calendar_gap(feats, raw_by_date):
    """Spot-check the first row after the absent 2011-03-10: the seven days
    after a missing day lose their lag history to dropna, so 2011-03-11..17
    are gone and 2011-03-18 is the first survivor. Row-position matching
    would put a different raw row here; date matching cannot. Raw file:
    temp=17.38, hum=52.5217, product 912.827..."""
    date = pd.Timestamp("2011-03-18")
    assert date in feats.dteday.values, "expected first row after the calendar gap"
    row = feats.set_index("dteday").loc[date]
    raw = raw_by_date.loc[date]
    assert row.temp_x_hum == pytest.approx(raw.temp * raw.hum)


def test_rolling_mean_excludes_today(feats):
    """cnt_roll_7 must be the mean of the 7 calendar days *before* today."""
    by_date = feats.set_index("dteday")[TARGET]
    date = feats.dteday.iloc[200]
    window = [date - pd.Timedelta(days=k) for k in range(1, 8)]
    if all(d in by_date.index for d in window):
        expected = sum(by_date[d] for d in window) / 7
        assert feats.set_index("dteday").cnt_roll_7[date] == pytest.approx(expected)


def test_no_missing_values(feats):
    assert feats[feature_columns(feats)].isna().sum().sum() == 0


def test_dates_are_sorted_and_unique(feats):
    assert feats.dteday.is_monotonic_increasing
    assert feats.dteday.is_unique
