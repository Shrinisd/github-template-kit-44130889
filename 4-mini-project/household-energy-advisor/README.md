# ⚡ Household Energy Advisor

An AI-powered web application that helps households understand their
electricity consumption, identify high-usage patterns, estimate
electricity bills, and discover practical ways to save energy.

## 🌐 Live Application

**[Open Household Energy
Advisor](https://household-energy-advisor-bysf2abvm2ytkeyw6gtqdt.streamlit.app/)**

## 📌 Project Overview

Household Energy Advisor makes electricity consumption easier to
understand through data analysis and AI-powered recommendations.

Users can upload household electricity usage data in CSV format or
explore the application using sample data. The application processes the
data using Python and Pandas, presents consumption trends through
visualizations, estimates electricity bills using a sample tariff
structure, and uses a Groq-powered AI model to generate energy-saving
recommendations.

The goal is to help users make informed decisions about their
electricity consumption.

## ✨ Key Features

-   **CSV Dataset Upload:** Upload household electricity consumption
    data.
-   **Data Validation:** Checks required columns and validates input
    values.
-   **Usage Analysis:** Calculates total, average, maximum, and minimum
    electricity consumption.
-   **Consumption Trends:** Displays daily, weekly, and monthly
    electricity usage.
-   **Peak Usage Detection:** Identifies days with high electricity
    consumption.
-   **Bill Estimation:** Estimates electricity bills using a progressive
    sample tariff.
-   **What-If Analysis:** Explore potential savings by reducing
    electricity consumption.
-   **AI Recommendations:** Generates practical energy-saving
    suggestions based on analyzed data.
-   **Interactive Dashboard:** Presents information through charts,
    metrics, and visual summaries.

## 🛠️ Technology Stack

  Technology                  Purpose
  --------------------------- --------------------------------------------
  Python                      Core programming language
  Streamlit                   Interactive web application
  Pandas                      Data processing and analysis
  Groq API                    AI-powered recommendations
  OpenAI GPT-OSS 120B         Language model used through Groq
  Git and GitHub              Version control and source code management
  Streamlit Community Cloud   Application deployment

## 🧠 How the AI Workflow Works

The application combines Python-based calculations with AI-generated
insights.

1.  The user uploads a household electricity consumption dataset.
2.  Pandas validates and processes the dataset.
3.  Python calculates consumption statistics and identifies peak usage
    days.
4.  Relevant analysis results are passed to the AI model through the
    Groq API.
5.  The AI model interprets consumption patterns and generates
    recommendations.
6.  The application displays the results through the Streamlit
    dashboard.

**Important:** Electricity bill calculations and savings estimates are
handled by Python, not by the AI model. This keeps financial
calculations consistent with the programmed tariff structure.

## 📊 Dataset Information

The application works with household electricity consumption data in CSV
format.

The dataset requires the following columns:

  Column         Description
  -------------- -----------------------------------
  `date`         Date of electricity consumption
  `house_id`     Household identifier
  `kwh_used`     Electricity consumed in kWh
  `ac_hours`     Daily air-conditioner usage hours
  `occupants`    Number of household occupants
  `avg_temp_c`   Average temperature in Celsius

The application validates uploaded data before performing analysis.

## 💰 Electricity Bill Estimation

The application uses a sample progressive electricity tariff to estimate
bills.

The tariff rates are illustrative and are not intended to represent the
official Tamil Nadu electricity tariff.

The bill calculator is implemented in Python and supports what-if
comparisons to estimate potential savings from reduced electricity
consumption.

## 🤖 AI Recommendation System

The application uses the **OpenAI GPT-OSS 120B** model through the Groq
API.

The AI recommendation system focuses on:

-   Understanding overall electricity consumption patterns.
-   Identifying high-consumption days.
-   Exploring possible relationships between AC usage, temperature, and
    electricity consumption.
-   Highlighting unusual usage patterns supported by the dataset.
-   Providing exactly five practical energy-saving recommendations.
-   Suggesting an overall strategy for reducing electricity consumption.

The AI is instructed not to invent missing data, appliance power
ratings, or unsupported savings figures.

## 🧪 Testing

The project includes an automated test suite using Python's `unittest`
framework.

**Recorded test results:**

  Test Metric                    Result
  ------------------- -----------------
  Total test cases                   14
  Passed                             14
  Failed                              0
  Testing framework     Python unittest

The tests cover:

-   Valid dataset loading.
-   Missing columns and empty datasets.
-   Invalid dates and negative consumption.
-   AC usage validation.
-   Summary calculations.
-   Daily, weekly, and monthly usage calculations.
-   Peak usage detection.
-   Electricity bill calculations.
-   Zero-usage bill calculation.
-   What-if savings calculations.

Detailed results are documented in `test-log.md`.

## 🔒 Responsible AI and Security

-   API credentials are stored outside the source code.
-   The Groq API key is accessed through local environment variables or
    Streamlit Cloud Secrets.
-   API keys should never be committed to GitHub.
-   AI recommendations are based on the available dataset.
-   The AI is instructed to distinguish measured information from
    assumptions.
-   Financial calculations are performed using Python rather than
    relying on AI-generated amounts.
-   The application avoids presenting unsupported consumption or savings
    estimates as facts.

## ⚙️ Installation and Local Setup

Follow these steps to run the project locally.

### 1. Clone the repository

``` bash
git clone https://github.com/Shrinisd/household-energy-advisor.git
```

### 2. Navigate into the project directory

``` bash
cd household-energy-advisor
```

### 3. Create a virtual environment

``` bash
python -m venv .venv
```

### 4. Activate the virtual environment

For macOS/Linux:

``` bash
source .venv/bin/activate
```

### 5. Install dependencies

``` bash
pip install -r requirements.txt
```

### 6. Configure the Groq API key

Create a `.env` file in the project root directory:

``` env
GROQ_API_KEY=your_actual_groq_api_key
```

Replace the placeholder with your own API key.

**Do not upload the `.env` file to GitHub.**

### 7. Run the application

``` bash
streamlit run app.py
```

The application will open in your browser.

## 📁 Project Structure

``` text
household-energy-advisor/
│
├── app.py
├── analysis.py
├── billing.py
├── ai_advisor.py
├── requirements.txt
├── test_project.py
├── test-log.md
├── README.md
├── .env.example
│
├── prompts/
│   └── usage_analysis.txt
│
└── data/
    └── sample_household_data.csv
```

*The project structure above is representative. Confirm filenames and
folders against the current GitHub repository.*

## ☁️ Deployment

The application is deployed using **Streamlit Community Cloud** and
connected to the GitHub repository.

**Live application:**\
https://household-energy-advisor-bysf2abvm2ytkeyw6gtqdt.streamlit.app/

Groq API credentials are configured through Streamlit Cloud Secrets
rather than being stored in the public repository.

## 🚀 Future Improvements

-   Integrate real-time smart meter data.
-   Support multiple household comparisons.
-   Improve electricity consumption forecasting.
-   Add appliance-level energy analysis.
-   Introduce more detailed monthly bill comparisons.
-   Provide downloadable energy consumption reports.
-   Explore machine learning models for predicting future electricity
    usage.

## 👨‍💻 Author

**Shrinivas H**

Electronics and Communication Engineering Student

GitHub: [Shrinisd](https://github.com/Shrinisd)

## 📜 License

This project is developed for educational and learning purposes.
