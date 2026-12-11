<div align="center">

# India's Agricultural Crop Production Analysis

### Transforming Agricultural Data into Actionable Insights

![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Streamlit](https://img.shields.io/badge/Streamlit-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white)
![Pandas](https://img.shields.io/badge/Pandas-150458?style=for-the-badge&logo=pandas&logoColor=white)
![Plotly](https://img.shields.io/badge/Plotly-3F4F75?style=for-the-badge&logo=plotly&logoColor=white)
![Excel](https://img.shields.io/badge/Excel-217346?style=for-the-badge&logo=microsoftexcel&logoColor=white)

[![Live Demo](https://img.shields.io/badge/Live_Dashboard-Launch_App-2E8B57?style=for-the-badge&logo=streamlit)](https://agricultural-crop-analysis.streamlit.app)

![Dataset](https://img.shields.io/badge/Dataset-1997--2020-green)
![Dashboard](https://img.shields.io/badge/Dashboard_Views-4-blue)
![Status](https://img.shields.io/badge/Status-Functional-brightgreen)

</div>

---

## Project Overview

India's Agricultural Crop Production Analysis is an interactive data analytics application designed to explore historical agricultural production, regional performance, seasonal patterns and crop productivity across India.

The application transforms agricultural data into interactive visualizations and analytical insights for farmers, policymakers, investors and researchers.

## Project Objectives

- Analyze historical agricultural production trends.
- Identify leading crops and producing states.
- Explore seasonal and regional production patterns.
- Compare agricultural productivity across regions.
- Support data-driven agricultural decision-making.
- Identify potential data-quality issues through validation.

## Interactive Dashboard Modules

| Module | Description |
|---|---|
| National Overview | National production trends, leading crops, seasonal distribution and geographical analysis |
| Farmer's View | Regional crop performance and historical productivity insights |
| Policy Analyst's View | Agricultural trends and regional comparisons for policy analysis |
| Investor's View | Historical production growth and agricultural performance insights |

## Key Features

- Interactive agricultural analytics dashboard.
- Dynamic year, state, crop and season filters.
- Historical production trend analysis.
- State-wise and crop-wise comparisons.
- Seasonal production visualizations.
- Interactive geographical production map.
- Year-on-year production growth analysis.
- Production-unit-aware aggregation.
- Suspicious record filtering.
- Dedicated data validation and quality checks.

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Application development and data processing |
| Streamlit | Interactive dashboard interface |
| Pandas | Data manipulation and aggregation |
| Plotly | Interactive charts and visualizations |
| OpenPyXL | Excel dataset processing |
| Git and GitHub | Version control and source code management |

## Dataset

The application uses a cleaned agricultural crop production dataset covering historical records from 1997 to 2020.

Dataset file: dataset/skillwallet_crop_cleaned.xlsx

The analysis includes agricultural dimensions such as:

- State
- Crop
- Crop year
- Season
- Cultivated area
- Production
- Yield
- Production units

Production is analyzed separately by compatible units, including tonnes, bales and nuts, to avoid misleading aggregate totals.

## Application Workflow

    Agricultural Dataset
            |
            v
    Data Loading and Validation
            |
            v
    Data Filtering and Aggregation
            |
            v
    Exploratory Data Analysis
            |
            v
    Interactive Plotly Visualizations
            |
            v
    Streamlit Analytics Dashboard

## Project Structure

    Indian-Agricultural-Crop-Analysis/
    |
    |-- app.py
    |-- validate_data.py
    |-- create_flagged_dataset.py
    |-- requirements.txt
    |-- README.md
    |-- .gitignore
    |
    |-- dataset/
    |   |-- skillwallet_crop_cleaned.xlsx
    |
    |-- Documentation/
        |-- Project_Report.md
        |-- app_original_reference.py

## Data Quality and Validation

The project includes dedicated scripts for identifying potential data-quality issues and validating agricultural records.

- validate_data.py performs data-quality and yield-formula checks.
- create_flagged_dataset.py generates a separate flagged dataset without deleting source records.
- Repeated production values near 958283.529897 are flagged as suspicious rather than treated as confirmed errors.
- Users can include or exclude flagged records through dashboard controls.
- Production_Normalized is excluded from aggregate production calculations because its definition has not been verified.

## Installation and Local Execution

### 1. Clone the repository

    git clone https://github.com/Sambangi-Asha/Indian-Agricultural-Crop-Analysis.git
    cd Indian-Agricultural-Crop-Analysis

### 2. Create a virtual environment

    python -m venv .venv

### 3. Activate the environment on Windows

    .\.venv\Scripts\Activate.ps1

### 4. Install dependencies

    python -m pip install -r requirements.txt

### 5. Run the application

    python -m streamlit run app.py

Open http://localhost:8501 in your browser.

## Live Application

Explore the interactive dashboard:

https://agricultural-crop-analysis.streamlit.app

## Limitations

- The available dataset covers 1997 to 2020.
- Historical production patterns are descriptive and do not guarantee future agricultural performance.
- Suspicious records require further verification.
- The geographical map requires an internet connection to retrieve boundary data.
- This repository contains the Python and Streamlit implementation.

## Future Enhancements

- Integration with updated agricultural datasets.
- Crop production forecasting using machine learning.
- Weather and rainfall data integration.
- Agricultural database integration.
- Enhanced geographical visualizations.
- Downloadable analytical reports.

## Author

### Sambangi Asha Jyothi

B.Tech - Artificial Intelligence and Data Science

Interested in Artificial Intelligence, Machine Learning, Data Analytics and intelligent application development.

[![GitHub](https://img.shields.io/badge/GitHub-181717?style=for-the-badge&logo=github&logoColor=white)](https://github.com/Sambangi-Asha/)
[![LinkedIn](https://img.shields.io/badge/LinkedIn-0077B5?style=for-the-badge&logo=linkedin&logoColor=white)](https://www.linkedin.com/in/sambangi-ashajyothi/)
[![Portfolio](https://img.shields.io/badge/Portfolio-8B5CF6?style=for-the-badge)](https://sambangi-asha.github.io/asha-protofolio/)

---

<div align="center">

**Empowering agricultural decisions through data-driven insights.**

</div>
