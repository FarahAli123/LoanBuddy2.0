
# Description: LoanBuddy Economic Recession Simulator

from pathlib import Path

import joblib
import pandas as pd


MODELS_DIR = Path(__file__).resolve().parents[1] / "models"


def load_recession_artifacts():
    """Load the saved recession model, preprocessor and features."""

    model = joblib.load(
        MODELS_DIR / "recession_model.pkl"
    )

    preprocessor = joblib.load(
        MODELS_DIR / "recession_preprocessor.pkl"
    )

    features = joblib.load(
        MODELS_DIR / "recession_features.pkl"
    )

    return model, preprocessor, features


class RecessionSimulator:
    """Simulate loan risk under different economic conditions."""

    def __init__(self):
        self.model, self.preprocessor, self.features = (
            load_recession_artifacts()
        )

    def prepare_data(self, loans):
        """Prepare loan data for the trained model."""

        data = loans.copy()

        missing_features = [
            feature for feature in self.features
            if feature not in data.columns
        ]

        if missing_features:
            raise ValueError(
                f"Missing features: {missing_features}"
            )

        if data.empty:
            raise ValueError("Loan dataset cannot be empty.")

        data = data[self.features].copy()

        categorical_features = [
            "NaicsCode",
            "BusinessType",
            "BusinessAge",
            "ProjectState",
            "ProjectCounty",
            "CollateralInd",
            "ProcessingMethod"
        ]

        for column in categorical_features:
            data[column] = data[column].astype(object)
            data[column] = data[column].map(
                lambda value: str(value)
                if pd.notna(value) else float("nan")
            )

        return self.preprocessor.transform(data)

    def predict(self, loan_details):
        """Predict default risk for an individual loan."""

        loan = pd.DataFrame([loan_details])

        processed_loan = self.prepare_data(loan)

        predicted_class = int(
            self.model.predict(processed_loan)[0]
        )

        default_index = self.model.classes_.tolist().index(1)

        default_score = float(
            self.model.predict_proba(processed_loan)[
                0, default_index
            ]
        )

        return predicted_class, default_score

    def simulate_scenario(
        self, loans, unemployment, interest_rate, inflation
    ):
        """Simulate a portfolio under specified economic conditions."""

        if not 0 <= unemployment <= 100:
            raise ValueError(
                "Unemployment must be between 0 and 100."
            )

        scenario_data = loans.copy()

        scenario_data["UNRATE"] = unemployment
        scenario_data["FEDFUNDS"] = interest_rate
        scenario_data["inflation_yoy_pct"] = inflation

        processed_data = self.prepare_data(scenario_data)

        predictions = self.model.predict(processed_data)

        default_index = self.model.classes_.tolist().index(1)

        probabilities = self.model.predict_proba(
            processed_data
        )[:, default_index]

        results = {
            "Unemployment": unemployment,
            "Interest Rate": interest_rate,
            "Inflation": inflation,
            "Total Loans": len(predictions),
            "Predicted Defaults": int(
                (predictions == 1).sum()
            ),
            "Predicted Non-Defaults": int(
                (predictions == 0).sum()
            ),
            "Predicted Default Rate": float(
                predictions.mean() * 100
            ),
            "Average Risk Score": float(
                probabilities.mean() * 100
            )
        }

        return results

    def compare_scenarios(self, loans):
        """Compare baseline, mild and severe recession scenarios."""

        economic_scenarios = {
            "Baseline": {
                "unemployment": 4.0,
                "interest_rate": 1.0,
                "inflation": 2.0
            },
            "Mild Recession": {
                "unemployment": 6.0,
                "interest_rate": 1.0,
                "inflation": 2.0
            },
            "Severe Recession": {
                "unemployment": 9.5,
                "interest_rate": 1.0,
                "inflation": 2.0
            }
        }

        scenario_results = {}

        for scenario_name, economic_values in economic_scenarios.items():

            scenario_results[scenario_name] = (
                self.simulate_scenario(
                    loans,
                    unemployment=economic_values["unemployment"],
                    interest_rate=economic_values["interest_rate"],
                    inflation=economic_values["inflation"]
                )
            )

        results_df = pd.DataFrame.from_dict(
            scenario_results,
            orient="index"
        )

        results_df.index.name = "Scenario"

        return results_df


if __name__ == "__main__":

    simulator = RecessionSimulator()

    print("Model loaded:", type(simulator.model).__name__)

    print(
        "Preprocessor loaded:",
        type(simulator.preprocessor).__name__
    )

    print("Total features:", len(simulator.features))

    print("\nRecession simulator initialized successfully!")

    print("Individual prediction method:",
          callable(simulator.predict))

    print("Scenario simulation method:",
          callable(simulator.simulate_scenario))

    print("Scenario comparison method:",
          callable(simulator.compare_scenarios))
