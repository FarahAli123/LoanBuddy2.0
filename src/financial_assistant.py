
# Description: LoanBuddy Financial Assistant
# Generates financial assessments using trained ML models.

import pandas as pd

from src.prediction_service import LoanPredictor
from src.recession_service import RecessionSimulator


class FinancialAssistant:
    """Generate loan risk assessments and financial recommendations."""

    def __init__(self):
        self.predictor = LoanPredictor()
        self.simulator = RecessionSimulator()

    def classify_risk(self, risk_score):
        """Classify the model score into a risk category."""

        if not 0 <= risk_score <= 1:
            raise ValueError("Risk score must be between 0 and 1.")

        if risk_score < 0.30:
            return "Low Risk"

        elif risk_score < 0.60:
            return "Moderate Risk"

        else:
            return "High Risk"

    def generate_recommendations(self, risk_category):
        """Generate recommendations based on the risk category."""

        recommendations = {
            "Low Risk": [
                "Maintain consistent loan repayments.",
                "Monitor business income and expenses.",
                "Maintain an emergency cash reserve."
            ],

            "Moderate Risk": [
                "Review monthly repayment capacity.",
                "Avoid unnecessary additional borrowing.",
                "Increase emergency cash reserves.",
                "Monitor changes in economic conditions."
            ],

            "High Risk": [
                "Carefully review the proposed loan amount.",
                "Evaluate business cash flow and existing debt.",
                "Consider discussing repayment options with a lender.",
                "Prepare a financial contingency plan.",
                "Consult a qualified financial advisor."
            ]
        }

        return recommendations[risk_category]

    def analyze_loan(self, loan_details):
        """Generate an individual loan assessment."""

        predicted_class, risk_score = self.predictor.predict(
            loan_details
        )

        risk_category = self.classify_risk(risk_score)

        recommendations = self.generate_recommendations(
            risk_category
        )

        return {
            "Loan Amount": loan_details["GrossApproval"],
            "Predicted Class": predicted_class,
            "Prediction": (
                "Default" if predicted_class == 1
                else "No Default"
            ),
            "Risk Score": round(risk_score * 100, 2),
            "Risk Category": risk_category,
            "Recommendations": recommendations
        }

    def analyze_recession(self, loan_details):
        """Analyze loan risk under three economic scenarios."""

        loans = pd.DataFrame([loan_details])

        results = self.simulator.compare_scenarios(loans)

        baseline = float(
            results.loc["Baseline", "Average Risk Score"]
        )

        mild = float(
            results.loc["Mild Recession", "Average Risk Score"]
        )

        severe = float(
            results.loc["Severe Recession", "Average Risk Score"]
        )

        risk_increase = severe - baseline

        if risk_increase > 0.0001:
            summary = (
                "The model predicts increased loan risk "
                "under higher unemployment."
            )
        else:
            summary = (
                "The model predicts no material increase "
                "in loan risk across these scenarios."
            )

        return {
            "Baseline Risk Score": round(baseline, 2),
            "Mild Recession Risk Score": round(mild, 2),
            "Severe Recession Risk Score": round(severe, 2),
            "Risk Increase": round(risk_increase, 2),
            "Economic Summary": summary
        }

    def generate_report(self, loan_details):
        """Combine loan prediction and recession analysis."""

        assessment = self.analyze_loan(loan_details)

        recession = self.analyze_recession(loan_details)

        report = [
            "=" * 50,
            "LOANBUDDY FINANCIAL ASSESSMENT",
            "=" * 50,
            "",
            f"Loan Amount: ${assessment['Loan Amount']:,.2f}",
            f"Prediction: {assessment['Prediction']}",
            f"Risk Score: {assessment['Risk Score']:.2f}%",
            f"Risk Category: {assessment['Risk Category']}",
            "",
            "FINANCIAL RECOMMENDATIONS",
            "-" * 50
        ]

        for index, recommendation in enumerate(
            assessment["Recommendations"], start=1
        ):
            report.append(f"{index}. {recommendation}")

        report.extend([
            "",
            "ECONOMIC RECESSION ANALYSIS",
            "-" * 50,
            f"Baseline: {recession['Baseline Risk Score']:.2f}%",
            f"Mild Recession: {recession['Mild Recession Risk Score']:.2f}%",
            f"Severe Recession: {recession['Severe Recession Risk Score']:.2f}%",
            f"Risk Increase: {recession['Risk Increase']:.2f} percentage points",
            "",
            recession["Economic Summary"],
            "",
            "DISCLAIMER",
            "Risk scores are not calibrated default probabilities.",
            "Recession scenarios are hypothetical stress tests.",
            "Recommendations are for informational purposes only.",
            "=" * 50
        ])

        return "\n".join(report)


if __name__ == "__main__":

    assistant = FinancialAssistant()

    sample_loan = {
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

    print("Financial Assistant initialized successfully!\n")

    report = assistant.generate_report(sample_loan)

    print(report)
