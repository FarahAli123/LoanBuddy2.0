import pytest

from src.financial_assistant import FinancialAssistant


@pytest.fixture(scope="module")
def assistant():
    return FinancialAssistant()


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
        "ProcessingMethod": "PLP"
    }


def test_risk_classification(assistant):
    assert assistant.classify_risk(0.10) == "Low Risk"
    assert assistant.classify_risk(0.45) == "Moderate Risk"
    assert assistant.classify_risk(0.80) == "High Risk"


def test_invalid_risk_score(assistant):
    with pytest.raises(ValueError):
        assistant.classify_risk(1.5)


def test_recommendations(assistant):
    for category in ["Low Risk", "Moderate Risk", "High Risk"]:
        recommendations = assistant.generate_recommendations(
            category
        )

        assert isinstance(recommendations, list)
        assert len(recommendations) > 0


def test_loan_analysis(assistant, sample_loan):
    result = assistant.analyze_loan(sample_loan)

    assert result["Loan Amount"] == 150000
    assert result["Predicted Class"] in (0, 1)
    assert 0 <= result["Risk Score"] <= 100
    assert len(result["Recommendations"]) > 0


def test_recession_analysis(assistant, sample_loan):
    result = assistant.analyze_recession(sample_loan)

    assert (
        result["Baseline Risk Score"]
        <= result["Mild Recession Risk Score"]
        <= result["Severe Recession Risk Score"]
    )


def test_financial_report(assistant, sample_loan):
    report = assistant.generate_report(sample_loan)

    assert isinstance(report, str)
    assert "LOANBUDDY FINANCIAL ASSESSMENT" in report
    assert "FINANCIAL RECOMMENDATIONS" in report
    assert "ECONOMIC RECESSION ANALYSIS" in report
    assert "DISCLAIMER" in report