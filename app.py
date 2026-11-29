import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from sklearn.linear_model import LinearRegression

# ==========================================
# PAGE SETTINGS
# ==========================================

st.set_page_config(
    page_title="WattWhisper AI",
    page_icon="⚡",
    layout="wide"
)

st.title("⚡ WattWhisper AI")
st.caption("AI-Powered Household Energy Monitoring")

# ==========================================
# MONTH ORDER
# ==========================================

MONTH_ORDER = [
    "January", "February", "March", "April",
    "May", "June", "July", "August",
    "September", "October", "November", "December"
]


def sort_months(data):
    data = data.copy()

    data["Month"] = pd.Categorical(
        data["Month"].astype(str).str.strip(),
        categories=MONTH_ORDER,
        ordered=True
    )

    return data.sort_values("Month").copy()


# ==========================================
# NAVIGATION
# ==========================================

st.sidebar.title("Navigation")

page = st.sidebar.radio(
    "Go to",
    ["Dashboard", "Appliance Analysis", "AI Insights", "Energy Reports"]
)


# ==========================================
# 1. DASHBOARD
# ==========================================

if page == "Dashboard":

    st.header("Energy Dashboard")

    if "energy_data" in st.session_state:

        data = sort_months(st.session_state["energy_data"])

        total = data["Consumption (kWh)"].sum()
        average = data["Consumption (kWh)"].mean()

        highest = data.loc[
            data["Consumption (kWh)"].idxmax()
        ]

        col1, col2, col3 = st.columns(3)

        col1.metric("Total Consumption", f"{total:.2f} kWh")
        col2.metric("Average Monthly Usage", f"{average:.2f} kWh")
        col3.metric("Highest Usage Month", str(highest["Month"]))

        st.divider()

        st.subheader("Monthly Energy Consumption")

        fig = px.bar(
            data,
            x="Month",
            y="Consumption (kWh)",
            category_orders={"Month": MONTH_ORDER},
            title="Monthly Electricity Consumption"
        )

        st.plotly_chart(fig, use_container_width=True)

        if "Estimated Cost (₹)" in data.columns:

            st.subheader("Monthly Electricity Cost")

            fig2 = px.line(
                data,
                x="Month",
                y="Estimated Cost (₹)",
                markers=True,
                category_orders={"Month": MONTH_ORDER},
                title="Monthly Electricity Cost"
            )

            st.plotly_chart(fig2, use_container_width=True)

    else:

        st.info(
            "No energy data uploaded yet. "
            "Go to Energy Reports and upload your CSV file."
        )


# ==========================================
# 2. APPLIANCE ANALYSIS
# ==========================================

elif page == "Appliance Analysis":

    st.header("Appliance Analysis")

    st.write(
        "Calculate electricity consumption and estimated costs "
        "for your household appliances."
    )

    st.subheader("Enter Appliance Details")

    appliance = st.selectbox(
        "Select Appliance",
        [
            "Refrigerator",
            "Air Conditioner",
            "Washing Machine",
            "Electric Kettle",
            "Television",
            "Fan",
            "Laptop",
            "Custom"
        ]
    )

    default_watts = {
        "Refrigerator": 150,
        "Air Conditioner": 1500,
        "Washing Machine": 500,
        "Electric Kettle": 1500,
        "Television": 100,
        "Fan": 75,
        "Laptop": 65,
        "Custom": 100
    }

    watts = st.number_input(
        "Power Rating (Watts)",
        min_value=1,
        max_value=10000,
        value=default_watts[appliance]
    )

    hours = st.number_input(
        "Daily Usage (Hours)",
        min_value=0.0,
        max_value=24.0,
        value=2.0,
        step=0.5
    )

    quantity = st.number_input(
        "Number of Appliances",
        min_value=1,
        max_value=100,
        value=1
    )

    rate = st.number_input(
        "Electricity Rate (₹ per kWh)",
        min_value=0.0,
        value=7.0,
        step=0.5
    )

    if st.button("Calculate Consumption"):

        daily_kwh = (watts * hours * quantity) / 1000
        monthly_kwh = daily_kwh * 30

        daily_cost = daily_kwh * rate
        monthly_cost = monthly_kwh * rate

        st.subheader("Energy Consumption Results")

        col1, col2 = st.columns(2)

        col1.metric("Daily Consumption", f"{daily_kwh:.2f} kWh")
        col2.metric("Monthly Consumption", f"{monthly_kwh:.2f} kWh")

        col3, col4 = st.columns(2)

        col3.metric("Daily Cost", f"₹{daily_cost:.2f}")
        col4.metric("Monthly Cost", f"₹{monthly_cost:.2f}")

        st.success(
            f"{quantity} {appliance}(s) consume approximately "
            f"{monthly_kwh:.2f} kWh per month."
        )


# ==========================================
# 3. AI INSIGHTS
# ==========================================

elif page == "AI Insights":

    st.header("AI Energy Insights")

    st.write(
        "Analyze household energy usage and discover ways "
        "to reduce electricity bills."
    )

    # HOUSEHOLD ENERGY PROFILE

    st.subheader("1. Household Energy Profile")

    appliances = {
        "Refrigerator": 150,
        "Air Conditioner": 1500,
        "Washing Machine": 500,
        "Electric Kettle": 1500,
        "Television": 100,
        "Fan": 75,
        "Laptop": 65
    }

    selected = st.multiselect(
        "Select your household appliances",
        list(appliances.keys()),
        default=["Refrigerator", "Fan", "Television"]
    )

    usage = {}

    for appliance in selected:

        usage[appliance] = st.number_input(
            f"{appliance} daily usage (hours)",
            min_value=0.0,
            max_value=24.0,
            value=2.0,
            step=0.5,
            key=f"insight_{appliance}"
        )

    rate = st.number_input(
        "Electricity rate (₹ per kWh)",
        min_value=0.0,
        value=7.0,
        step=0.5,
        key="insight_rate"
    )

    # ENERGY ANALYSIS

    if st.button("Analyze Energy Usage"):

        if not selected:

            st.warning("Please select at least one appliance.")

        else:

            consumption = {}

            for appliance in selected:

                daily = appliances[appliance] * usage[appliance] / 1000
                consumption[appliance] = daily

            total_daily = sum(consumption.values())
            total_monthly = total_daily * 30
            monthly_bill = total_monthly * rate

            st.divider()

            st.subheader("2. Energy Analysis Results")

            col1, col2, col3 = st.columns(3)

            col1.metric("Daily Usage", f"{total_daily:.2f} kWh")
            col2.metric("Monthly Usage", f"{total_monthly:.2f} kWh")
            col3.metric("Estimated Monthly Bill", f"₹{monthly_bill:.2f}")

            st.subheader("3. Appliance-wise Consumption")

            st.bar_chart(consumption)

            highest = max(consumption, key=consumption.get)

            st.warning(
                f"{highest} is your highest energy-consuming appliance."
            )

            st.subheader("4. Appliance-wise Cost Analysis")

            for appliance, daily in consumption.items():

                monthly_energy = daily * 30
                monthly_cost = monthly_energy * rate

                st.write(
                    f"**{appliance}:** "
                    f"{monthly_energy:.2f} kWh/month | "
                    f"₹{monthly_cost:.2f}/month"
                )

            # RECOMMENDATIONS

            st.subheader("5. Personalized Energy Recommendations")

            recommendations = {
                "Refrigerator": "Check door seals, maintain proper cooling settings and avoid frequent door opening.",
                "Air Conditioner": "Use a moderate temperature setting, clean filters regularly and reduce unnecessary operating hours.",
                "Washing Machine": "Run full loads and use energy-saving wash modes whenever possible.",
                "Electric Kettle": "Heat only the amount of water you need.",
                "Television": "Switch off the television completely when not in use.",
                "Fan": "Switch off fans in unoccupied rooms.",
                "Laptop": "Enable power-saving mode and unplug the charger when not needed."
            }

            for appliance in selected:

                st.info(
                    f"**{appliance}:** {recommendations[appliance]}"
                )

            # POTENTIAL SAVINGS

            st.subheader("6. Potential Energy Savings")

            savings_kwh = total_monthly * 0.10
            savings_money = savings_kwh * rate

            col1, col2 = st.columns(2)

            col1.metric(
                "Potential Monthly Savings",
                f"₹{savings_money:.2f}"
            )

            col2.metric(
                "Energy Reduction",
                f"{savings_kwh:.2f} kWh"
            )

            st.success(
                "Reducing household energy consumption by 10% "
                "could lower your estimated electricity bill."
            )

    # ==========================================
    # 7. MACHINE LEARNING: ENERGY PREDICTION
    # ==========================================

    st.divider()

    st.subheader("7. Machine Learning: Energy Prediction")

    st.write(
        "Predict next month's electricity consumption "
        "using a Linear Regression machine-learning model."
    )

    if "energy_data" in st.session_state:

        prediction_data = st.session_state["energy_data"].copy()

        prediction_data["Month"] = (
            prediction_data["Month"].astype(str).str.strip()
        )

        prediction_data["Consumption (kWh)"] = pd.to_numeric(
            prediction_data["Consumption (kWh)"],
            errors="coerce"
        )

        prediction_data = prediction_data.dropna(
            subset=["Month", "Consumption (kWh)"]
        )

        month_numbers = {
            month: index + 1
            for index, month in enumerate(MONTH_ORDER)
        }

        prediction_data["Month_Number"] = (
            prediction_data["Month"].map(month_numbers)
        )

        prediction_data = prediction_data.dropna(
            subset=["Month_Number"]
        )

        prediction_data = prediction_data.sort_values(
            "Month_Number"
        ).reset_index(drop=True)

        if len(prediction_data) >= 3:

            month_values = prediction_data["Month_Number"].tolist()

            consecutive = all(
                (month_values[i] % 12) + 1 == month_values[i + 1]
                for i in range(len(month_values) - 1)
            )

            if consecutive:

                X = [[i] for i in range(len(prediction_data))]

                y = prediction_data["Consumption (kWh)"].values

                model = LinearRegression()

                model.fit(X, y)

                next_prediction = model.predict(
                    [[len(prediction_data)]]
                )[0]

                next_prediction = max(0, next_prediction)

                last_month = str(
                    prediction_data.iloc[-1]["Month"]
                )

                next_month_number = (
                    month_numbers[last_month] % 12
                ) + 1

                next_month = MONTH_ORDER[next_month_number - 1]

                next_month_label = next_month

                if last_month == "December":
                    next_month_label += " (next year)"

                st.success(
                    "Machine-learning model trained successfully!"
                )

                st.metric(
                    f"Predicted Consumption for {next_month_label}",
                    f"{next_prediction:.2f} kWh"
                )

                st.caption(
                    "Model: Scikit-learn Linear Regression. "
                    "The model learns a trend from your uploaded monthly data."
                )

                # ==========================================
                # ACTUAL VS PREDICTED GRAPH
                # ==========================================

                st.subheader("Energy Consumption Prediction Graph")

                actual_months = prediction_data["Month"].tolist()

                actual_values = (
                    prediction_data["Consumption (kWh)"].tolist()
                )

                fig_prediction = go.Figure()

                # Actual consumption line

                fig_prediction.add_trace(
                    go.Scatter(
                        x=actual_months,
                        y=actual_values,
                        mode="lines+markers",
                        name="Actual Consumption",
                        line=dict(width=3)
                    )
                )

                # Predicted consumption line

                fig_prediction.add_trace(
                    go.Scatter(
                        x=[
                            actual_months[-1],
                            next_month_label
                        ],
                        y=[
                            actual_values[-1],
                            next_prediction
                        ],
                        mode="lines+markers",
                        name="Predicted Consumption",
                        line=dict(
                            dash="dash",
                            width=3
                        ),
                        marker=dict(size=10)
                    )
                )

                fig_prediction.update_layout(
                    title="Actual vs Predicted Energy Consumption",
                    xaxis_title="Month",
                    yaxis_title="Electricity Consumption (kWh)",
                    hovermode="x unified",
                    template="plotly_white"
                )

                st.plotly_chart(
                    fig_prediction,
                    use_container_width=True
                )

                st.caption(
                    "Solid line: Actual energy consumption. "
                    "Dashed line: Predicted energy consumption."
                )

                st.info(
                    "This prediction is experimental and is based "
                    "on your uploaded monthly data. More historical "
                    "data can help improve model evaluation."
                )

            else:

                st.warning(
                    "Please upload at least 3 consecutive months "
                    "of energy consumption data."
                )

        else:

            st.warning(
                "Upload at least 3 months of energy data "
                "to train the prediction model."
            )

    else:

        st.info(
            "Upload your monthly energy CSV in Energy Reports "
            "to use the prediction feature."
        )

    st.caption(
        "Appliance recommendations use predefined rules. "
        "The consumption prediction uses a trained Linear Regression model."
    )


# ==========================================
# 4. ENERGY REPORTS
# ==========================================

elif page == "Energy Reports":

    st.header("Energy Reports")

    st.write("Monthly Household Energy Consumption Report")

    st.subheader("Upload Your Own Energy Data")

    uploaded_file = st.file_uploader(
        "Choose a CSV file",
        type=["csv"]
    )

    if uploaded_file is not None:

        try:

            user_data = pd.read_csv(uploaded_file)

            required_columns = [
                "Month",
                "Consumption (kWh)"
            ]

            if all(col in user_data.columns for col in required_columns):

                user_data["Consumption (kWh)"] = pd.to_numeric(
                    user_data["Consumption (kWh)"],
                    errors="coerce"
                )

                user_data = user_data.dropna(
                    subset=["Consumption (kWh)", "Month"]
                )

                if not user_data.empty:

                    st.session_state["energy_data"] = user_data.copy()

                    st.success("CSV uploaded successfully!")

                else:

                    st.error("Your CSV contains no valid energy readings.")

            else:

                st.error(
                    "CSV must contain Month and Consumption (kWh) columns."
                )

        except Exception as error:

            st.error(f"Unable to read CSV: {error}")

    # DISPLAY UPLOADED DATA

    if "energy_data" in st.session_state:

        user_data = sort_months(st.session_state["energy_data"])

        st.divider()

        st.subheader("Uploaded Energy Data")

        st.dataframe(user_data, use_container_width=True)

        st.subheader("Automatic Energy Analysis")

        total = user_data["Consumption (kWh)"].sum()
        average = user_data["Consumption (kWh)"].mean()

        highest = user_data.loc[
            user_data["Consumption (kWh)"].idxmax()
        ]

        lowest = user_data.loc[
            user_data["Consumption (kWh)"].idxmin()
        ]

        col1, col2 = st.columns(2)

        col1.metric("Total Consumption", f"{total:.2f} kWh")
        col2.metric("Average Monthly Usage", f"{average:.2f} kWh")

        col3, col4 = st.columns(2)

        col3.metric(
            "Highest Consumption",
            f"{highest['Consumption (kWh)']:.2f} kWh",
            str(highest["Month"])
        )

        col4.metric(
            "Lowest Consumption",
            f"{lowest['Consumption (kWh)']:.2f} kWh",
            str(lowest["Month"])
        )

        st.subheader("Your Energy Consumption")

        fig = px.bar(
            user_data,
            x="Month",
            y="Consumption (kWh)",
            category_orders={"Month": MONTH_ORDER},
            title="Monthly Energy Consumption"
        )

        st.plotly_chart(fig, use_container_width=True)

        if "Estimated Cost (₹)" in user_data.columns:

            st.subheader("Your Electricity Costs")

            fig2 = px.bar(
                user_data,
                x="Month",
                y="Estimated Cost (₹)",
                category_orders={"Month": MONTH_ORDER},
                title="Monthly Electricity Costs"
            )

            st.plotly_chart(fig2, use_container_width=True)

    else:

        st.info("Upload your CSV file to see your energy analysis.")

    # SAMPLE REPORT

    st.divider()

    st.subheader("Sample Monthly Energy Report")

    months = [
        "June",
        "July",
        "August",
        "September",
        "October",
        "November"
    ]

    consumption = [120, 145, 110, 160, 135, 125]

    costs = [value * 7 for value in consumption]

    report = pd.DataFrame({
        "Month": months,
        "Consumption (kWh)": consumption,
        "Estimated Cost (₹)": costs
    })

    st.subheader("Sample Consumption Chart")

    fig3 = px.bar(
        report,
        x="Month",
        y="Consumption (kWh)",
        category_orders={"Month": MONTH_ORDER}
    )

    st.plotly_chart(fig3, use_container_width=True)

    st.subheader("Detailed Energy Report")

    st.dataframe(report, use_container_width=True)

    csv = report.to_csv(index=False).encode("utf-8")

    st.download_button(
        label="Download Energy Report (CSV)",
        data=csv,
        file_name="WattWhisper_Energy_Report.csv",
        mime="text/csv"
    )
