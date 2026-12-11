# Project Report: India's Agricultural Crop Production Analysis

## 1. Project Overview
This project explores historical agricultural crop data in India through interactive data analysis and visualizations. The dashboard is designed around three stakeholder perspectives: a small-scale farmer, a government policy analyst, and an agribusiness investor.

## 2. Problem Understanding
Agricultural decisions are affected by crop selection, seasonal patterns, regional differences and historical production changes. The project organizes historical records into an interactive dashboard to support exploration of these patterns.

## 3. Stakeholder Scenarios
- **Small-Scale Farmer:** Explore crop yield, seasonal performance and historical crop trends.
- **Government Policy Analyst:** Compare state-level production, recorded yield and cultivated area.
- **Agribusiness Investor:** Explore crop and state production patterns and year-on-year changes.

## 4. Dataset
The supplied cleaned Excel dataset is `skillwallet_crop_cleaned.xlsx`. It contains 345,407 records and fields including State_Name, District_Name, Crop, Crop_Year, Season, Area, Production, Production_Units and Yield. The supplied dataset covers 1997–2020. Production units include Tonnes, Bales and Nuts.

## 5. Tools and Technologies
- Python
- Pandas
- Plotly
- Streamlit
- Excel / XLSX
- PyCharm (development environment)

## 6. Data Preparation and Validation
The dataset was inspected for missing values, duplicate records, numeric validity and yield arithmetic. The yield formula checked was `round(Production / Area, 2)` for nonzero area values.

A repeated Production value of approximately `958283.529897` occurs in 4,961 records across multiple years, states and districts. This pattern is flagged as suspicious for review. The available cleaned dataset alone does not establish the root cause, so the records are not described as confirmed errors. The original rows are preserved.

The `Production_Normalized` field is not used as a production total because its exact transformation could not be verified. Production totals are calculated from `Production` after selecting one production unit, so Tonnes, Bales and Nuts are not added together.

## 7. Dashboard Modules
1. **National Overview:** Crop rankings, yearly production, season distribution, state rankings and a state map.
2. **Farmer's View:** Crop yield comparison, seasonal production, individual crop yield trends and crop details.
3. **Policy Analyst's View:** State production, mean recorded yield, cultivated area and a state performance table.
4. **Investor's View:** Crop and state production rankings, historical production and year-on-year production change.

## 8. Running the Project
Install dependencies using `pip install -r requirements.txt`, then run `streamlit run app.py`. Full setup instructions are in the project README.

## 9. Limitations and Pending Requirements
The current implementation is Python + Streamlit. The original SmartBridge project brief also mentions SQL/database storage, Tableau, Flask web integration, Story scenes, formal performance testing and a demonstration video. These components are not included as completed implementations in this package and need to be addressed if required by the evaluator.

The historical dataset supplied here covers 1997–2020, although the project brief scenario mentions 1997–2021. The actual supplied data coverage is used in this project report.

## 10. Conclusion
The project provides an interactive way to explore historical agricultural records from farmer, policy and investor perspectives. Production comparisons are unit-specific, and suspicious repeated-value records are explicitly flagged to make data-quality limitations visible.
