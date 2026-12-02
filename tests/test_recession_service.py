import pandas as pd
import pytest

from xgboost import XGBClassifier
from sklearn.compose import ColumnTransformer
from src.recession_service import RecessionSimulator


@pytest.fixture(scope="module")
def simulator():
    return RecessionSimulator()


@pytest.fixture
def sample_loan():
    return {
        "GrossApproval": 150000,
        "SBAGuaranteedApproval": 112500,
        "InitialInterestRate": 6.5,
        "TermInMonths": 120,
        "NaicsCode": "541330",
        "BusinessType": "CORPORATION",
        "BusinessAge": "Existing or more than 2 years old",
        "ProjectState": "NJ",
        "ProjectCounty": "HUDSON",
        "CollateralInd": "Y",
        "ProcessingMethod": "PLP",
        "UNRATE": 4.0,
        "FEDFUNDS": 1.0,
        "inflation_yoy_pct": 2.0
    }


def test_model_loading(simulator):
    assert isinstance(simulator.model, XGBClassifier)
    assert isinstance(simulator.preprocessor, ColumnTransformer)
    assert len(simulator.features) == 14


def test_individual_prediction(simulator, sample_loan):
    predicted_class, risk_score = simulator.predict(sample_loan)

    assert predicted_class in (0, 1)
    assert 0 <= risk_score <= 1


def test_scenario_simulation(simulator, sample_loan):
    loans = pd.DataFrame([sample_loan])

    result = simulator.simulate_scenario(
        loans,
        unemployment=6.0,
        interest_rate=1.0,
        inflation=2.0
    )

    assert result["Total Loans"] == 1

    assert (
        result["Predicted Defaults"]
        + result["Predicted Non-Defaults"]
        == 1
    )

    assert 0 <= result["Average Risk Score"] <= 100


def test_scenario_comparison(simulator, sample_loan):
    loans = pd.DataFrame([sample_loan])

    results = simulator.compare_scenarios(loans)

    assert len(results) == 3

    assert list(results.index) == [
        "Baseline",
        "Mild Recession",
        "Severe Recession"
    ]


def test_monotonic_unemployment(simulator, sample_loan):
    loans = pd.DataFrame([sample_loan])

    results = simulator.compare_scenarios(loans)

    scores = results["Average Risk Score"]

    assert scores.iloc[0] <= scores.iloc[1] + 1e-6
    assert scores.iloc[1] <= scores.iloc[2] + 1e-6