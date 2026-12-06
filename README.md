# LoanBuddy 2.0

**Janki Desai and Farah Ali**  
Stevens Institute of Technology  
CPE 551 - Engineering Programming: Python  
Final Course Project · Fall 2026

LoanBuddy 2.0 is a Python desktop application that uses a trained XGBoost model to estimate loan default risk based on historical SBA loan data. Users can change loan information, such as the loan amount, interest rate, and loan term, and compare the model's predictions.

The application also includes a recession simulator that compares loan risk under baseline, mild recession, and severe recession scenarios. The financial assistant uses the prediction and simulation results to provide a financial assessment and recommendations. Users can also export their financial assessment as a report.

A separate notebook combines monthly economic data from FRED and calculates year-over-year inflation.

## Set up the project

We tested LoanBuddy with Python 3.14.7. Open the `LoanBuddy2.0` project in PyCharm and run the commands below in the **Terminal** tab from the folder that contains this README. If your terminal uses `python3`, substitute it for `python` in each command.

First, check that your Python installation can open a Tkinter window.

```bash
python -m tkinter
```

Close the test window once it opens. If Python reports that `tkinter` or `_tkinter` is missing, use a Python installation that includes Tkinter.

Install the dependencies used to run LoanBuddy 2.0 and process the data.

```bash
python -m pip install scikit-learn==1.9.1 numpy==2.5.4 scipy==1.18.1 pandas==3.1.1 joblib==1.6.0 matplotlib==3.11.2 customtkinter xgboost==3.4.1
```

### Additional setup for macOS

If XGBoost fails to load because OpenMP is missing, install Homebrew from https://brew.sh/ and run the following command:

```bash
brew install libomp
```

Once OpenMP is installed, continue with the instructions below to run the application.

## Run LoanBuddy 2.0

```bash
python -m gui.dashboard
```

The application opens the main dashboard, where users can access the loan prediction, recession simulator, and financial assistant features.

The app loads previously trained models and preprocessors from the `models/` folder. The saved model files are included in the repository, so users do not need to retrain the models before running the application.

### Loan prediction

1. Select **Loan Prediction** from the sidebar.
2. Enter or modify the loan amount, SBA guaranteed amount, interest rate, loan term, and other loan information.
3. Generate a prediction to view the predicted loan outcome, default risk score, and risk category.
4. Try changing the interest rate to `8.5` or `12` and compare the results.
5. Reset the form to return to the original loan values.

The SBA guaranteed amount cannot exceed the total loan amount. The predicted class may stay the same even if the risk score changes. The score represents the model's estimated risk and does not guarantee whether a loan will default.

### Recession simulator

1. Select **Recession Simulator** from the sidebar.
2. Adjust the unemployment rate, federal funds rate, and inflation rate using the sliders.
3. Run a simulation to view the results under the selected economic conditions.
4. Compare the baseline, mild recession, and severe recession scenarios.
5. Reset the economic conditions to return to the original values.

The simulator allows users to compare how changes in economic conditions may affect loan risk.

### Financial assistant

1. Select **Financial Assistant** from the sidebar.
2. Generate a financial assessment based on the loan information.
3. Review the predicted risk, financial recommendations, and recession analysis.
4. Copy the financial report or download it as a text file.

The financial assistant helps users understand the results from the loan prediction and recession simulator.

## Run the automated tests

```bash
python -m pip install pytest
python -m pytest tests/ -q
```

The test suite checks the loan prediction service, FRED data processing, recession simulator, and financial assistant.

- The loan prediction tests check that the saved model and preprocessor load and that the loan prediction works through both the service function and the `LoanPredictor` class.
- The FRED tests check that `FredData` combines the monthly series by date and calculates year-over-year inflation, including when the prior year's CPI is missing.
- The recession simulator tests check model loading, predictions, and comparisons between different economic scenarios.
- The financial assistant tests check risk classification, financial recommendations, and financial report generation.

## Work with the notebooks

### SBA loan exploration

`01_sba_exploration.ipynb` shows how we explored and cleaned the SBA loan records, prepared the model inputs, and compared prediction models. To rerun it from the beginning, place the original SBA 7(a) CSVs in `data/raw/` and run the cells in order.

### FRED economic data

`02_fred_exploration.ipynb` uses the `FredData` class in `src/fred_data.py`. To rerun it, make sure these three files are in `data/raw/`:

- `UNRATE.csv` — unemployment rate
- `CPIAUCSL.csv` — Consumer Price Index
- `FEDFUNDS.csv` — Federal funds rate

Run the notebook cells in order. The notebook combines the series by month, calculates year-over-year inflation where both CPI values are available, and saves the result to `data/processed/fred_monthly.csv`.

## Data sources

- SBA loan data: https://data.sba.gov/dataset/7a-504-foia
- FRED economic data: https://fred.stlouisfed.org/

## Project limitations

LoanBuddy 2.0 uses historical data to estimate loan default risk. The model's predictions do not guarantee future loan outcomes.

The recession simulator uses hypothetical economic conditions to compare loan risk under different scenarios. The financial assistant provides general recommendations based on the program's results.

This application was developed for educational purposes.