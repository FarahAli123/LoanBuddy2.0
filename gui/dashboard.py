
# LoanBuddy 2.0 - Financial Risk Management Dashboard

import customtkinter as ctk
import pandas as pd
import math

from tkinter import messagebox, filedialog
from matplotlib.figure import Figure
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg

from src.financial_assistant import FinancialAssistant


# ==========================================
# APPLICATION APPEARANCE
# ==========================================

ctk.set_appearance_mode("light")
ctk.set_default_color_theme("blue")

NAVY = "#0F172A"
BLUE = "#2563EB"
BACKGROUND = "#F1F5F9"
WHITE = "#FFFFFF"
GREEN = "#15803D"
RED = "#DC2626"
ORANGE = "#D97706"
GRAY = "#64748B"
DARK = "#1E293B"


class LoanBuddyDashboard(ctk.CTk):

    def __init__(self):
        super().__init__()

        self.title("LoanBuddy 2.0 | Financial Risk Management")
        self.geometry("1400x850")
        self.minsize(1050, 700)
        self.configure(fg_color=BACKGROUND)

        self.assistant = FinancialAssistant()

        self.inputs = {}
        self.latest_report = ""
        self.chart_canvas = None
        self.category_cache = {}

        self.loan_details = self.default_loan_details()

        self.grid_columnconfigure(1, weight=1)
        self.grid_rowconfigure(0, weight=1)

        self.create_sidebar()

        self.content = ctk.CTkScrollableFrame(
            self,
            fg_color=BACKGROUND,
            corner_radius=0
        )

        self.content.grid(
            row=0,
            column=1,
            sticky="nsew",
            padx=15,
            pady=15
        )

        self.show_dashboard()

    # ==========================================
    # DEFAULT LOAN VALUES
    # ==========================================

    def default_loan_details(self):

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
            "ProcessingMethod": "Preferred Lenders Program"
        }

    # ==========================================
    # SIDEBAR
    # ==========================================

    def create_sidebar(self):

        sidebar = ctk.CTkFrame(
            self,
            width=240,
            corner_radius=0,
            fg_color=NAVY
        )

        sidebar.grid(
            row=0,
            column=0,
            sticky="nsew"
        )

        sidebar.grid_propagate(False)

        ctk.CTkLabel(
            sidebar,
            text="LoanBuddy",
            font=("Segoe UI", 30, "bold"),
            text_color=WHITE
        ).pack(pady=(35, 0))

        ctk.CTkLabel(
            sidebar,
            text="FINANCIAL INTELLIGENCE",
            font=("Segoe UI", 11),
            text_color="#94A3B8"
        ).pack(pady=(0, 40))

        navigation = [
            ("Dashboard", self.show_dashboard),
            ("Loan Prediction", self.show_prediction),
            ("Recession Simulator", self.show_recession),
            ("Financial Assistant", self.show_assistant),
            ("Export Report", self.export_report)
        ]

        for text, command in navigation:

            ctk.CTkButton(
                sidebar,
                text=text,
                command=command,
                height=46,
                anchor="w",
                corner_radius=8,
                fg_color="transparent",
                hover_color="#334155",
                text_color=WHITE,
                font=("Segoe UI", 15)
            ).pack(
                fill="x",
                padx=15,
                pady=5
            )

        ctk.CTkLabel(
            sidebar,
            text="LoanBuddy 2.0\nStevens Institute of Technology",
            text_color="#94A3B8",
            font=("Segoe UI", 11)
        ).pack(side="bottom", pady=25)

    # ==========================================
    # COMMON GUI FUNCTIONS
    # ==========================================

    def clear_content(self):

        self.chart_canvas = None

        for widget in self.content.winfo_children():
            widget.destroy()

    def page_title(self, title, subtitle):

        ctk.CTkLabel(
            self.content,
            text=title,
            font=("Segoe UI", 30, "bold"),
            text_color=DARK
        ).pack(
            anchor="w",
            padx=15,
            pady=(15, 0)
        )

        ctk.CTkLabel(
            self.content,
            text=subtitle,
            font=("Segoe UI", 14),
            text_color=GRAY,
            wraplength=800,
            justify="left"
        ).pack(
            anchor="w",
            padx=15,
            pady=(5, 25)
        )

    def create_card(self, parent):

        return ctk.CTkFrame(
            parent,
            fg_color=WHITE,
            corner_radius=15
        )

    def metric_card(self, parent, title, value, color):

        card = self.create_card(parent)

        card.pack(
            side="left",
            fill="both",
            expand=True,
            padx=7,
            pady=5
        )

        ctk.CTkLabel(
            card,
            text=title,
            font=("Segoe UI", 13),
            text_color=GRAY
        ).pack(pady=(20, 5))

        ctk.CTkLabel(
            card,
            text=value,
            font=("Segoe UI", 30, "bold"),
            text_color=color
        ).pack(pady=(0, 20))

    # ==========================================
    # DASHBOARD PAGE
    # ==========================================

    def show_dashboard(self):

        self.clear_content()

        self.page_title(
            "Financial Overview",
            "Machine learning-powered loan risk assessment "
            "and economic stress testing."
        )

        metrics = ctk.CTkFrame(
            self.content,
            fg_color="transparent"
        )

        metrics.pack(fill="x", padx=8)

        self.metric_card(
            metrics,
            "Loan Model Accuracy",
            "90.44%",
            GREEN
        )

        self.metric_card(
            metrics,
            "Recession Model Accuracy",
            "90.21%",
            BLUE
        )

        self.metric_card(
            metrics,
            "Historical Loans",
            "514,742",
            DARK
        )

        self.metric_card(
            metrics,
            "Backend Tests Passed",
            "16/16",
            GREEN
        )

        card = self.create_card(self.content)

        card.pack(
            fill="x",
            padx=15,
            pady=20
        )

        ctk.CTkLabel(
            card,
            text="Historical Portfolio Stress Test",
            font=("Segoe UI", 20, "bold"),
            text_color=DARK
        ).pack(
            anchor="w",
            padx=20,
            pady=15
        )

        self.draw_chart(
            card,
            ["Baseline", "Mild Recession", "Severe Recession"],
            [13.68, 14.29, 14.42],
            "Predicted Default Rate (%)"
        )

        ctk.CTkLabel(
            card,
            text="Historical test portfolio: 115,204 loans. "
                 "Hypothetical unemployment scenarios.",
            text_color=GRAY,
            font=("Segoe UI", 12),
            wraplength=750
        ).pack(pady=(0, 15))

        overview = self.create_card(self.content)

        overview.pack(
            fill="x",
            padx=15,
            pady=10
        )

        ctk.CTkLabel(
            overview,
            text="Explore LoanBuddy",
            font=("Segoe UI", 21, "bold"),
            text_color=DARK
        ).pack(
            anchor="w",
            padx=20,
            pady=15
        )

        modules = [
            (
                "Loan Default Prediction",
                "Evaluate a borrower's predicted default risk.",
                self.show_prediction
            ),
            (
                "Economic Recession Simulator",
                "Explore risk under changing economic conditions.",
                self.show_recession
            ),
            (
                "Financial Assistant",
                "Generate financial assessments and recommendations.",
                self.show_assistant
            )
        ]

        for title, description, command in modules:

            row = ctk.CTkFrame(
                overview,
                fg_color=BACKGROUND,
                corner_radius=8
            )

            row.pack(
                fill="x",
                padx=20,
                pady=7
            )

            ctk.CTkLabel(
                row,
                text=title,
                font=("Segoe UI", 15, "bold"),
                text_color=DARK
            ).pack(
                anchor="w",
                padx=15,
                pady=(12, 0)
            )

            ctk.CTkLabel(
                row,
                text=description,
                text_color=GRAY,
                wraplength=650
            ).pack(
                anchor="w",
                padx=15
            )

            ctk.CTkButton(
                row,
                text="Open Module",
                command=command,
                fg_color=BLUE,
                width=130
            ).pack(
                anchor="e",
                padx=15,
                pady=10
            )

    # ==========================================
    # RETRIEVE TRAINED MODEL CATEGORIES
    # ==========================================

    def get_raw_categories(self, feature):

        if feature in self.category_cache:
            return self.category_cache[feature]

        preprocessor = self.assistant.predictor.preprocessor

        for name, transformer, columns in preprocessor.transformers_:

            if isinstance(transformer, str):
                continue

            if isinstance(columns, str):
                columns = [columns]

            try:
                column_names = list(columns)
            except TypeError:
                continue

            if feature not in column_names:
                continue

            if hasattr(transformer, "named_steps"):

                steps = transformer.named_steps.values()

            else:

                steps = [transformer]

            for step in steps:

                if hasattr(step, "categories_"):

                    index = column_names.index(feature)

                    categories = [
                        value
                        for value in step.categories_[index]
                        if not pd.isna(value)
                    ]

                    self.category_cache[feature] = categories
                    return categories
        raise ValueError(
            f"Training categories not found for {feature}."
        )
    def get_category_values(self, feature):
        return [
            str(value)
            for value in self.get_raw_categories(feature)
        ]
    def normalize_category(self, feature, value):

            categories = self.get_raw_categories(feature)

            value = str(value).strip()

            for category in categories:

                if str(category).strip().casefold() == value.casefold():
                    return category

                if feature == "NaicsCode":

                    try:

                        if float(category) == float(value):
                            return category

                    except (ValueError, TypeError):
                        continue

            raise ValueError(
                f"Invalid value for {feature}: {value}. "
                "Please select a valid value from the dropdown."
            )


    # ==========================================
    # LOAN PREDICTION PAGE
    # ==========================================

    def show_prediction(self):

        self.clear_content()

        self.page_title(
            "Loan Default Prediction",
            "Enter or modify loan information to calculate "
            "the predicted default risk."
        )

        form = self.create_card(self.content)

        form.pack(
            fill="x",
            padx=15,
            pady=5
        )

        form.grid_columnconfigure(0, weight=1)
        form.grid_columnconfigure(1, weight=1)

        fields = [
            ("Loan Amount ($)", "GrossApproval"),
            ("SBA Guaranteed Amount ($)", "SBAGuaranteedApproval"),
            ("Loan Interest Rate (%)", "InitialInterestRate"),
            ("Loan Term (Months)", "TermInMonths"),
            ("Industry / NAICS Code", "NaicsCode"),
            ("Business Type", "BusinessType"),
            ("Business Age", "BusinessAge"),
            ("Project State", "ProjectState"),
            ("Project County", "ProjectCounty"),
            ("Collateral Indicator", "CollateralInd"),
            ("Processing Method", "ProcessingMethod")
        ]

        categorical_fields = [
            "NaicsCode",
            "BusinessType",
            "BusinessAge",
            "ProjectState",
            "ProjectCounty",
            "CollateralInd",
            "ProcessingMethod"
        ]

        self.inputs = {}

        for index, (label, key) in enumerate(fields):

            row = (index // 2) * 2
            column = index % 2

            ctk.CTkLabel(
                form,
                text=label,
                font=("Segoe UI", 13, "bold"),
                text_color=DARK
            ).grid(
                row=row,
                column=column,
                sticky="w",
                padx=20,
                pady=(15, 5)
            )

            if key in categorical_fields:

                try:

                    values = self.get_category_values(key)

                except Exception as error:

                    messagebox.showerror(
                        "Category Loading Error",
                        str(error)
                    )

                    return

                widget = ctk.CTkComboBox(
                    form,
                    values=values,
                    height=38
                )

                widget.set(str(self.loan_details[key]))

            else:

                widget = ctk.CTkEntry(
                    form,
                    height=38
                )

                widget.insert(
                    0,
                    str(self.loan_details[key])
                )

            widget.grid(
                row=row + 1,
                column=column,
                sticky="ew",
                padx=20,
                pady=(0, 5)
            )

            self.inputs[key] = widget

        ctk.CTkLabel(
            form,
            text="The SBA guaranteed amount must not exceed "
                 "the total loan amount.",
            text_color=GRAY,
            font=("Segoe UI", 12),
            wraplength=700
        ).grid(
            row=12,
            column=0,
            columnspan=2,
            padx=20,
            pady=(15, 0),
            sticky="w"
        )

        ctk.CTkButton(
            form,
            text="Analyze Loan Risk",
            command=self.run_prediction,
            height=45,
            fg_color=BLUE,
            font=("Segoe UI", 15, "bold")
        ).grid(
            row=13,
            column=0,
            padx=20,
            pady=25,
            sticky="ew"
        )

        ctk.CTkButton(
            form,
            text="Reset Form",
            command=self.reset_form,
            height=45,
            fg_color=GRAY
        ).grid(
            row=13,
            column=1,
            padx=20,
            pady=25,
            sticky="ew"
        )

        self.prediction_result = self.create_card(self.content)

        self.prediction_result.pack(
            fill="x",
            padx=15,
            pady=20
        )

        ctk.CTkLabel(
            self.prediction_result,
            text="Prediction results will appear here.",
            text_color=GRAY
        ).pack(pady=30)

    # ==========================================
    # COLLECT CURRENT USER INPUTS
    # ==========================================

    def collect_loan_details(self):

        details = {}

        numeric_fields = [
            "GrossApproval",
            "SBAGuaranteedApproval",
            "InitialInterestRate",
            "TermInMonths"
        ]

        for key, widget in self.inputs.items():

            value = widget.get().strip()

            if not value:

                raise ValueError(
                    f"{key} cannot be empty."
                )

            if key in numeric_fields:

                try:

                    number = float(
                        value.replace(",", "")
                    )

                except ValueError:

                    raise ValueError(
                        f"{key} must contain a valid number."
                    )

                if not math.isfinite(number):

                    raise ValueError(
                        f"{key} must be a finite number."
                    )

                details[key] = number

            else:

                details[key] = self.normalize_category(
                    key,
                    value
                )

        if details["GrossApproval"] <= 0:

            raise ValueError(
                "Loan amount must be positive."
            )

        if not (
            0 <= details["SBAGuaranteedApproval"]
            <= details["GrossApproval"]
        ):

            raise ValueError(
                "SBA guaranteed amount cannot exceed "
                "the total loan amount and cannot be negative."
            )

        if not 0 <= details["InitialInterestRate"] <= 100:

            raise ValueError(
                "Interest rate must be between 0 and 100."
            )

        if details["TermInMonths"] <= 0:

            raise ValueError(
                "Loan term must be positive."
            )

        if not details["TermInMonths"].is_integer():

            raise ValueError(
                "Loan term must be a whole number."
            )

        details["TermInMonths"] = int(
            details["TermInMonths"]
        )

        return details

    # ==========================================
    # RUN LOAN PREDICTION
    # ==========================================

    def run_prediction(self):

        for widget in self.prediction_result.winfo_children():
            widget.destroy()

        try:

            # Read the current values every time.
            loan_details = self.collect_loan_details()

            print("\n" + "=" * 60)
            print("CURRENT LOAN INPUTS")
            print("=" * 60)

            for key, value in loan_details.items():

                print(
                    f"{key}: {value} "
                    f"({type(value).__name__})"
                )

            # Submit current inputs to the existing backend.
            result = self.assistant.analyze_loan(
                loan_details.copy()
            )

            print("\nMODEL PREDICTION RESULT")
            print(result)
            print("=" * 60)

            risk = result["Risk Category"]
            score = float(result["Risk Score"])
            prediction = result["Prediction"]

            if not math.isfinite(score):

                raise ValueError(
                    "The model returned an invalid risk score."
                )

            if not 0 <= score <= 100:

                raise ValueError(
                    "The risk score must be between 0 and 100."
                )

            # Save the successfully evaluated loan.
            self.loan_details = loan_details
            self.latest_report = ""

            color = {
                "Low Risk": GREEN,
                "Moderate Risk": ORANGE,
                "High Risk": RED
            }.get(risk, BLUE)

            ctk.CTkLabel(
                self.prediction_result,
                text="Loan Assessment Result",
                font=("Segoe UI", 22, "bold"),
                text_color=DARK
            ).pack(pady=(20, 5))

            ctk.CTkLabel(
                self.prediction_result,
                text=f"{score:.4f}%",
                font=("Segoe UI", 45, "bold"),
                text_color=color
            ).pack(pady=5)

            ctk.CTkLabel(
                self.prediction_result,
                text=risk,
                font=("Segoe UI", 22, "bold"),
                text_color=color
            ).pack()

            ctk.CTkLabel(
                self.prediction_result,
                text=f"Prediction: {prediction}",
                font=("Segoe UI", 17),
                text_color=DARK
            ).pack(pady=10)

            progress = ctk.CTkProgressBar(
                self.prediction_result,
                width=400,
                height=15,
                progress_color=color
            )

            progress.pack(pady=5)
            progress.set(score / 100)

            ctk.CTkLabel(
                self.prediction_result,
                text="Model score, not a calibrated probability.",
                text_color=GRAY
            ).pack(pady=(5, 15))

            # Display the actual loan evaluated.
            summary = ctk.CTkFrame(
                self.prediction_result,
                fg_color=BACKGROUND,
                corner_radius=10
            )

            summary.pack(
                fill="x",
                padx=25,
                pady=(5, 20)
            )

            ctk.CTkLabel(
                summary,
                text="Evaluated Loan Details",
                font=("Segoe UI", 17, "bold"),
                text_color=DARK
            ).pack(
                anchor="w",
                padx=20,
                pady=(15, 10)
            )

            evaluated_fields = [
                (
                    "Loan Amount",
                    f"${loan_details['GrossApproval']:,.2f}"
                ),
                (
                    "SBA Guaranteed Amount",
                    f"${loan_details['SBAGuaranteedApproval']:,.2f}"
                ),
                (
                    "Interest Rate",
                    f"{loan_details['InitialInterestRate']}%"
                ),
                (
                    "Loan Term",
                    f"{loan_details['TermInMonths']} months"
                ),
                (
                    "Industry / NAICS",
                    str(loan_details["NaicsCode"])
                ),
                (
                    "Business Type",
                    str(loan_details["BusinessType"])
                ),
                (
                    "Business Age",
                    str(loan_details["BusinessAge"])
                ),
                (
                    "State",
                    str(loan_details["ProjectState"])
                ),
                (
                    "County",
                    str(loan_details["ProjectCounty"])
                ),
                (
                    "Collateral",
                    str(loan_details["CollateralInd"])
                ),
                (
                    "Processing Method",
                    str(loan_details["ProcessingMethod"])
                )
            ]

            for label, value in evaluated_fields:

                ctk.CTkLabel(
                    summary,
                    text=f"{label}: {value}",
                    font=("Segoe UI", 13),
                    text_color=DARK,
                    wraplength=700,
                    justify="left"
                ).pack(
                    anchor="w",
                    padx=20,
                    pady=3
                )

            ctk.CTkLabel(
                summary,
                text="Prediction generated using the inputs above.",
                text_color=GRAY,
                font=("Segoe UI", 12)
            ).pack(pady=15)

            ctk.CTkButton(
                self.prediction_result,
                text="Run Economic Stress Test",
                command=self.show_recession,
                fg_color=NAVY,
                height=40
            ).pack(
                fill="x",
                padx=25,
                pady=(0, 8)
            )

            ctk.CTkButton(
                self.prediction_result,
                text="Generate Financial Assessment",
                command=self.show_assistant,
                fg_color=BLUE,
                height=40
            ).pack(
                fill="x",
                padx=25,
                pady=(0, 20)
            )

        except Exception as error:

            print("\nPREDICTION ERROR:")
            print(type(error).__name__, str(error))

            for widget in self.prediction_result.winfo_children():
                widget.destroy()

            ctk.CTkLabel(
                self.prediction_result,
                text="Prediction failed",
                font=("Segoe UI", 20, "bold"),
                text_color=RED
            ).pack(pady=(20, 5))

            ctk.CTkLabel(
                self.prediction_result,
                text=str(error),
                text_color=GRAY,
                wraplength=700
            ).pack(
                padx=20,
                pady=(5, 20)
            )

            messagebox.showerror(
                "Prediction Error",
                str(error)
            )

    # ==========================================
    # RESET FORM
    # ==========================================

    def reset_form(self):

        self.loan_details = self.default_loan_details()
        self.latest_report = ""

        self.show_prediction()

    # ==========================================
    # RECESSION SIMULATOR PAGE
    # ==========================================

    def show_recession(self):

        self.clear_content()

        self.page_title(
            "Economic Recession Simulator",
            "Adjust economic conditions to explore changes "
            "in predicted loan risk."
        )

        card = self.create_card(self.content)

        card.pack(
            fill="x",
            padx=15,
            pady=5
        )

        ctk.CTkLabel(
            card,
            text=(
                f"Selected Loan: "
                f"${self.loan_details['GrossApproval']:,.2f}"
            ),
            font=("Segoe UI", 19, "bold"),
            text_color=DARK
        ).pack(
            anchor="w",
            padx=20,
            pady=(15, 5)
        )

        ctk.CTkLabel(
            card,
            text=(
                f"County: {self.loan_details['ProjectCounty']} | "
                f"State: {self.loan_details['ProjectState']} | "
                f"Loan Rate: "
                f"{self.loan_details['InitialInterestRate']}%"
            ),
            text_color=GRAY,
            font=("Segoe UI", 13)
        ).pack(
            anchor="w",
            padx=20,
            pady=(0, 10)
        )

        self.unemployment = ctk.DoubleVar(value=4.0)
        self.interest_rate = ctk.DoubleVar(value=1.0)
        self.inflation = ctk.DoubleVar(value=2.0)

        self.create_slider(
            card,
            "Unemployment Rate",
            self.unemployment,
            3.8,
            10.0
        )

        self.create_slider(
            card,
            "Federal Funds Rate",
            self.interest_rate,
            0.07,
            1.91
        )

        self.create_slider(
            card,
            "Inflation Rate",
            self.inflation,
            -1.48,
            3.81
        )

        ctk.CTkButton(
            card,
            text="Run Custom Simulation",
            command=self.run_custom_simulation,
            height=42,
            fg_color=BLUE
        ).pack(
            fill="x",
            padx=20,
            pady=(20, 8)
        )

        ctk.CTkButton(
            card,
            text="Compare Three Recession Scenarios",
            command=self.compare_recession,
            height=42,
            fg_color=NAVY
        ).pack(
            fill="x",
            padx=20,
            pady=(0, 8)
        )

        ctk.CTkButton(
            card,
            text="Reset Economic Conditions",
            command=self.show_recession,
            height=42,
            fg_color=GRAY
        ).pack(
            fill="x",
            padx=20,
            pady=(0, 20)
        )

        self.recession_result = self.create_card(self.content)

        self.recession_result.pack(
            fill="x",
            padx=15,
            pady=20
        )

        ctk.CTkLabel(
            self.recession_result,
            text="Run a simulation to view results.",
            text_color=GRAY
        ).pack(pady=30)

    # ==========================================
    # CREATE INTERACTIVE SLIDERS
    # ==========================================

    def create_slider(
        self,
        parent,
        title,
        variable,
        minimum,
        maximum
    ):

        row = ctk.CTkFrame(
            parent,
            fg_color="transparent"
        )

        row.pack(
            fill="x",
            padx=20,
            pady=(10, 0)
        )

        ctk.CTkLabel(
            row,
            text=title,
            font=("Segoe UI", 15, "bold"),
            text_color=DARK
        ).pack(side="left")

        value_label = ctk.CTkLabel(
            row,
            text=f"{variable.get():.2f}%",
            font=("Segoe UI", 17, "bold"),
            text_color=BLUE
        )

        value_label.pack(side="right")

        slider = ctk.CTkSlider(
            parent,
            from_=minimum,
            to=maximum,
            variable=variable,
            number_of_steps=200,
            command=lambda value: value_label.configure(
                text=f"{value:.2f}%"
            )
        )

        slider.pack(
            fill="x",
            padx=20,
            pady=(5, 15)
        )

    # ==========================================
    # RUN CUSTOM RECESSION SIMULATION
    # ==========================================

    def run_custom_simulation(self):

        for widget in self.recession_result.winfo_children():
            widget.destroy()

        try:

            loans = pd.DataFrame(
                [self.loan_details]
            )

            unemployment = self.unemployment.get()
            interest_rate = self.interest_rate.get()
            inflation = self.inflation.get()

            print("\nCUSTOM RECESSION SIMULATION")
            print("Loan details:", self.loan_details)
            print("Unemployment:", unemployment)
            print("Federal funds rate:", interest_rate)
            print("Inflation:", inflation)

            result = self.assistant.simulator.simulate_scenario(
                loans,
                unemployment=unemployment,
                interest_rate=interest_rate,
                inflation=inflation
            )

            print("Simulation result:", result)

            score = float(
                result["Average Risk Score"]
            )

            prediction = (
                "Default"
                if result["Predicted Defaults"] == 1
                else "No Default"
            )

            ctk.CTkLabel(
                self.recession_result,
                text="Custom Scenario Result",
                font=("Segoe UI", 22, "bold"),
                text_color=DARK
            ).pack(pady=(20, 5))

            ctk.CTkLabel(
                self.recession_result,
                text=f"{score:.4f}%",
                font=("Segoe UI", 45, "bold"),
                text_color=BLUE
            ).pack(pady=10)

            ctk.CTkLabel(
                self.recession_result,
                text=f"Prediction: {prediction}",
                font=("Segoe UI", 18),
                text_color=DARK
            ).pack(pady=5)

            ctk.CTkLabel(
                self.recession_result,
                text=(
                    f"Unemployment: {unemployment:.2f}% | "
                    f"Federal Funds Rate: {interest_rate:.2f}% | "
                    f"Inflation: {inflation:.2f}%"
                ),
                font=("Segoe UI", 13),
                text_color=DARK,
                wraplength=700
            ).pack(pady=10)

            ctk.CTkLabel(
                self.recession_result,
                text="Hypothetical scenario, not an actual forecast.",
                text_color=GRAY
            ).pack(pady=(5, 20))

        except Exception as error:

            ctk.CTkLabel(
                self.recession_result,
                text="Simulation failed.",
                text_color=RED
            ).pack(pady=20)

            messagebox.showerror(
                "Simulation Error",
                str(error)
            )

    # ==========================================
    # COMPARE RECESSION SCENARIOS
    # ==========================================

    def compare_recession(self):

        for widget in self.recession_result.winfo_children():
            widget.destroy()

        try:

            loans = pd.DataFrame(
                [self.loan_details]
            )

            results = self.assistant.simulator.compare_scenarios(
                loans
            )

            print("\nRECESSION SCENARIO COMPARISON")
            print(results)

            ctk.CTkLabel(
                self.recession_result,
                text="Recession Scenario Comparison",
                font=("Segoe UI", 22, "bold"),
                text_color=DARK
            ).pack(pady=15)

            self.draw_chart(
                self.recession_result,
                results.index.tolist(),
                results["Average Risk Score"].tolist(),
                "Model Risk Score (%)"
            )

            increase = (
                results.loc[
                    "Severe Recession",
                    "Average Risk Score"
                ]
                -
                results.loc[
                    "Baseline",
                    "Average Risk Score"
                ]
            )

            ctk.CTkLabel(
                self.recession_result,
                text=(
                    f"Risk score change: "
                    f"{increase:+.4f} percentage points"
                ),
                font=("Segoe UI", 16, "bold"),
                text_color=BLUE
            ).pack(pady=10)

            ctk.CTkLabel(
                self.recession_result,
                text="Predefined scenarios vary unemployment only. "
                     "Interest rates and inflation remain constant.",
                text_color=GRAY,
                wraplength=700
            ).pack(pady=(0, 20))

        except Exception as error:

            ctk.CTkLabel(
                self.recession_result,
                text="Scenario comparison failed.",
                text_color=RED
            ).pack(pady=20)

            messagebox.showerror(
                "Comparison Error",
                str(error)
            )

    # ==========================================
    # MATPLOTLIB CHART
    # ==========================================

    def draw_chart(
        self,
        parent,
        labels,
        values,
        ylabel
    ):

        figure = Figure(
            figsize=(8, 3.5),
            dpi=100,
            facecolor=WHITE
        )

        ax = figure.add_subplot(111)

        bars = ax.bar(
            labels,
            values,
            color=[GREEN, ORANGE, RED],
            width=0.5
        )

        ax.set_ylabel(ylabel)

        ax.set_ylim(
            0,
            max(10, max(values) * 1.25)
        )

        ax.spines["top"].set_visible(False)
        ax.spines["right"].set_visible(False)

        ax.grid(
            axis="y",
            alpha=0.2
        )

        ax.set_axisbelow(True)

        for bar, value in zip(bars, values):

            ax.text(
                bar.get_x() + bar.get_width() / 2,
                bar.get_height(),
                f"{value:.2f}%",
                ha="center",
                va="bottom",
                fontsize=12,
                fontweight="bold"
            )

        figure.tight_layout()

        self.chart_canvas = FigureCanvasTkAgg(
            figure,
            master=parent
        )

        self.chart_canvas.draw()

        self.chart_canvas.get_tk_widget().pack(
            fill="both",
            expand=True,
            padx=20,
            pady=10
        )

    # ==========================================
    # FINANCIAL ASSISTANT PAGE
    # ==========================================

    def show_assistant(self):

        self.clear_content()

        self.page_title(
            "AI Financial Assistant",
            "Model-driven financial assessments, recommendations "
            "and economic risk summaries."
        )

        card = self.create_card(self.content)

        card.pack(
            fill="x",
            padx=15,
            pady=5
        )

        ctk.CTkLabel(
            card,
            text=(
                f"Selected Loan: "
                f"${self.loan_details['GrossApproval']:,.2f}"
            ),
            font=("Segoe UI", 19, "bold"),
            text_color=DARK
        ).pack(
            anchor="w",
            padx=20,
            pady=(20, 5)
        )

        ctk.CTkLabel(
            card,
            text=(
                f"County: {self.loan_details['ProjectCounty']} | "
                f"State: {self.loan_details['ProjectState']} | "
                f"Interest Rate: "
                f"{self.loan_details['InitialInterestRate']}%"
            ),
            font=("Segoe UI", 13),
            text_color=GRAY
        ).pack(
            anchor="w",
            padx=20,
            pady=(0, 15)
        )

        ctk.CTkButton(
            card,
            text="Generate Financial Assessment",
            command=self.generate_assessment,
            height=45,
            fg_color=BLUE
        ).pack(
            fill="x",
            padx=20,
            pady=(0, 15)
        )

        self.report_box = ctk.CTkTextbox(
            card,
            height=500,
            font=("Consolas", 14),
            fg_color=BACKGROUND,
            text_color=DARK,
            corner_radius=10
        )

        self.report_box.pack(
            fill="both",
            expand=True,
            padx=20,
            pady=10
        )

        self.report_box.insert(
            "1.0",
            self.latest_report or
            "Click Generate Financial Assessment to begin."
        )

        self.report_box.configure(
            state="disabled"
        )

        ctk.CTkButton(
            card,
            text="Download Financial Report",
            command=self.export_report,
            height=42,
            fg_color=GREEN
        ).pack(
            fill="x",
            padx=20,
            pady=(10, 8)
        )

        ctk.CTkButton(
            card,
            text="Copy Financial Report",
            command=self.copy_report,
            height=42,
            fg_color=NAVY
        ).pack(
            fill="x",
            padx=20,
            pady=(0, 20)
        )

    # ==========================================
    # GENERATE FINANCIAL ASSESSMENT
    # ==========================================

    def generate_assessment(self):

        try:

            print("\nGENERATING FINANCIAL ASSESSMENT")
            print(self.loan_details)

            self.latest_report = self.assistant.generate_report(
                self.loan_details.copy()
            )

            self.report_box.configure(
                state="normal"
            )

            self.report_box.delete(
                "1.0",
                "end"
            )

            self.report_box.insert(
                "1.0",
                self.latest_report
            )

            self.report_box.configure(
                state="disabled"
            )

        except Exception as error:

            self.latest_report = ""

            self.report_box.configure(
                state="normal"
            )

            self.report_box.delete(
                "1.0",
                "end"
            )

            self.report_box.insert(
                "1.0",
                f"Assessment failed: {error}"
            )

            self.report_box.configure(
                state="disabled"
            )

            messagebox.showerror(
                "Assessment Error",
                str(error)
            )

    # ==========================================
    # COPY FINANCIAL REPORT
    # ==========================================

    def copy_report(self):

        if not self.latest_report:

            messagebox.showwarning(
                "No Report",
                "Please generate a financial assessment first."
            )

            return

        self.clipboard_clear()
        self.clipboard_append(self.latest_report)

        messagebox.showinfo(
            "Success",
            "Financial report copied to clipboard."
        )

    # ==========================================
    # REPORT EXPORT
    # ==========================================

    def export_report(self):

        try:

            if not self.latest_report:

                self.latest_report = self.assistant.generate_report(
                    self.loan_details.copy()
                )

            file_path = filedialog.asksaveasfilename(
                defaultextension=".txt",
                initialfile="LoanBuddy_Financial_Report.txt",
                filetypes=[
                    ("Text Files", "*.txt")
                ]
            )

            if file_path:

                with open(
                    file_path,
                    "w",
                    encoding="utf-8"
                ) as file:

                    file.write(
                        self.latest_report
                    )

                messagebox.showinfo(
                    "Success",
                    "Financial report saved successfully!"
                )

        except Exception as error:

            messagebox.showerror(
                "Export Error",
                str(error)
            )


# ==========================================
# START APPLICATION
# ==========================================

if __name__ == "__main__":

    app = LoanBuddyDashboard()

    app.mainloop()
