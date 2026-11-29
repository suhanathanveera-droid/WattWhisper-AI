# WattWhisper-AI
# WattWhisper AI

**AI-Powered Household Energy Monitoring and Prediction System**

WattWhisper AI is a Python-based household energy monitoring application designed to analyze electricity consumption, estimate energy costs, generate energy-saving recommendations, and predict future electricity usage using Machine Learning.

## Features

- **Energy Dashboard:** View total consumption, average monthly usage, and electricity consumption trends.
- **Appliance Analysis:** Calculate daily and monthly electricity consumption and estimated costs for household appliances.
- **AI Energy Insights:** Analyze household energy usage and receive personalized energy-saving recommendations.
- **Energy Prediction:** Uses Scikit-learn's Linear Regression model to predict next month's electricity consumption.
- **Visual Reports:** Interactive charts to compare monthly energy consumption and actual versus predicted usage.
- **CSV Data Upload:** Upload your own monthly electricity consumption data for analysis.

## Technologies Used

- Python
- Streamlit
- Pandas
- NumPy
- Plotly
- Scikit-learn
- Machine Learning (Linear Regression)

## Machine Learning

WattWhisper AI uses a Linear Regression model to learn consumption trends from uploaded monthly electricity data and predict the following month's energy usage.

The prediction feature requires at least three consecutive months of consumption data.

## Installation and Setup

1. Clone the repository:

   `git clone https://github.com/suhanathanveera-droid/WattWhisper-AI.git`

2. Open the project folder:

   `cd WattWhisper-AI`

3. Install the required libraries:

   `pip install -r requirements.txt`

4. Run the application:

   `streamlit run app.py`

## Input Data Format

Upload a CSV file containing monthly electricity consumption data.

Required columns:

- `Month`
- `Consumption (kWh)`

Optional column:

- `Estimated Cost (₹)`

## Project Objective

The objective of WattWhisper AI is to make household energy monitoring easier by helping users understand electricity usage, estimate expenses, identify energy-consuming appliances, and explore future consumption trends.

## Developer

**Suhana Thanveera A.**

GitHub: [suhanathanveera-droid](https://github.com/suhanathanveera-droid)

---

*Developed as an Applied AI project for household energy monitoring and analysis.*
