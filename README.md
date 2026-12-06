# LoanBuddy 2.0

**Janki Desai and Farah Ali**  
Stevens Institute of Technology  
CPE 551 - Engineering Programming: Python  
Final Course Project · Fall 2026

LoanBuddy 2.0 is a Python desktop application that uses a trained XGBoost model to estimate loan default risk based on historical SBA loan data. Users can enter or change loan information, such as the loan amount, interest rate, and loan term, and compare the model's predictions.

The application also includes a recession simulator that compares loan risk under baseline, mild recession, and severe recession scenarios. The financial assistant uses the prediction and simulation results to provide a financial assessment and recommendations. Users can also export their financial assessment as a report.

A separate notebook combines monthly economic data from FRED and calculates year-over-year inflation.

## Set up the project

We used Python 3.14.7 for this project. Open the `LoanBuddy2.0` project in PyCharm and run the commands below in the **Terminal** tab from the folder that contains this README. If your terminal uses `python3`, substitute it for `python` in each command.

First, check that Tkinter is working.

```bash
python -m tkinter
```

Close the test window once it opens. If Python reports that `tkinter` or `_tkinter` is missing, use a Python installation that includes Tkinter.

Install the libraries needed to run LoanBuddy 2.0.

```bash
python -m pip install scikit-learn==1.9.1 numpy==2.5.4 scipy==1.18.1 pandas==3.1.1 joblib==1.6.0 matplotlib==3.11.2 customtkinter xgboost==3.4.1
```

### Additional setup for macOS

XGBoost requires OpenMP on macOS. If OpenMP is missing, install Homebrew from https://brew.sh/ and follow the installation instructions.

If Homebrew is installed but the `brew` command is not working, users running Bash on an Apple Silicon Mac can run:

```bash
echo 'eval "$(/opt/homebrew/bin/brew shellenv bash)"' >> ~/.bash_profile
eval "$(/opt/homebrew/bin/brew shellenv bash)"
```

Check that Homebrew is working:

```bash
brew --version
```

Install OpenMP:

```bash
brew install libomp
```

Check that XGBoost is working:

```bash
python -c "import xgboost; print(xgboost.__version__)"
```

## Run LoanBuddy 2.0

```bash
python -m gui.dashboard
```

The application opens the main dashboard, where users can access the loan prediction, recession simulator, and financial assistant.

The app uses the saved models and preprocessors from the `models/` folder. These files are included in the repository, so users do not need to retrain the models or run the notebooks before opening the application.

### Loan prediction

1. Select **Loan Prediction** from the sidebar.
2. Enter or change the loan amount, SBA guaranteed amount, interest rate, loan term, and other loan information.
3. Generate a prediction to view the predicted loan outcome, default risk score, and risk category.
4. Try changing the interest rate to `8.5` or `12` and compare the results.
5. Reset the form to return to the original loan values.

The SBA guaranteed amount cannot exceed the total loan amount. The predicted class may stay the same even if the risk score changes.

### Recession simulator

1. Select **Recession Simulator** from the sidebar.
2. Adjust the unemployment rate, federal funds rate, and inflation rate using the sliders.
3. Run a simulation to view the results under the selected economic conditions.
4. Compare the baseline, mild recession, and severe recession scenarios.
5. Reset the economic conditions to return to the original values.

The simulator allows users to compare how changes in economic conditions may affect loan risk.

### Financial assistant

1. Select **Financial Assistant** from the sidebar.
2. Generate a financial assessment using the loan information.
3. Review the predicted risk, financial recommendations, and recession analysis.
4. Copy the financial report or download it as a text file.

The financial assistant helps users understand the results from the loan prediction and recession simulator.

## Run the automated tests

```bash
python -m pip install pytest
python -m pytest tests/ -q
```

The test suite checks the following parts of the application:

- Loan prediction: loading the saved model and preprocessor and generating predictions.
- FRED data: combining the monthly datasets and calculating year-over-year inflation.
- Recession simulator: loading the model and comparing different economic scenarios.
- Financial assistant: checking risk categories, recommendations, and report generation.

## Work with the notebooks

### SBA loan exploration

`01_sba_exploration.ipynb` shows how we explored and cleaned the SBA loan data, prepared the model inputs, and compared different prediction models.

To rerun the notebook, place the following SBA 7(a) datasets in `data/raw/`:

- `FOIA_7a_FY2010_FY2019_asof_260930.csv`
- `FOIA_7a_FY2020_Present_asof_260930.csv`

Run the notebook cells in order. These datasets are needed for rerunning the notebook, not for opening the application.

### FRED economic data

`02_fred_exploration.ipynb` uses the `FredData` class in `src/fred_data.py`. To rerun it, make sure these three files are in `data/raw/`:

- `UNRATE.csv` — unemployment rate
- `CPIAUCSL.csv` — Consumer Price Index
- `FEDFUNDS.csv` — federal funds rate

Run the notebook cells in order. The notebook combines the datasets by month, calculates year-over-year inflation, and saves the results to `data/processed/fred_monthly.csv`.

## Data sources

- SBA loan data: https://data.sba.gov/dataset/7a-504-foia
- FRED economic data: https://fred.stlouisfed.org/

## Project limitations

LoanBuddy 2.0 uses historical data to estimate loan default risk, but its predictions are not guaranteed.

The recession simulator uses hypothetical economic conditions to compare loan risk. The financial assistant provides general recommendations based on the program's results.

We created this application for our Python course project and for educational purposes.