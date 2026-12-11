# India's Agricultural Crop Production Analysis

A Python + Streamlit agricultural analytics dashboard based on the supplied cleaned Excel dataset.

## Included
- `app.py` — four interactive dashboard views:
  - National Overview
  - Farmer's View
  - Policy Analyst's View
  - Investor's View
- `dataset/skillwallet_crop_cleaned.xlsx` — original cleaned dataset
- `validate_data.py` — data-quality and yield-formula checks
- `create_flagged_dataset.py` — creates a separate flagged copy without deleting source rows
- `requirements.txt` — Python dependencies
- `Documentation/Project_Report.md` — project overview, methodology, findings and limitations

## Run on Windows / PyCharm

1. Extract the ZIP file.
2. Open the extracted `India_Agriculture_Analytics` folder in PyCharm.
3. Open the PyCharm Terminal.
4. Create a virtual environment (recommended):

   ```bash
   python -m venv .venv
   ```

5. Activate it:

   ```bash
   .venv\Scripts\activate
   ```

6. Install requirements:

   ```bash
   pip install -r requirements.txt
   ```

7. Run the dashboard:

   ```bash
   streamlit run app.py
   ```

8. Open the local address shown in the terminal (normally `http://localhost:8501`).

## Data notes
- The dashboard filters production by one selected production unit at a time (Tonnes, Bales or Nuts). It does not add incompatible units together.
- The dashboard flags records whose Production is approximately `958283.529897`. These are suspicious repeated-value records, not confirmed errors. The sidebar option lets you include or exclude them from dashboard calculations.
- The dashboard uses the original Excel dataset. The separate flagged dataset can be generated with `python create_flagged_dataset.py`.
- `Production_Normalized` is not used as an aggregate production total because its formula/meaning has not been verified.
- The dataset currently supplied covers 1997–2020. Do not report 2021 coverage based only on the project brief.

## Important scope note
This ZIP contains the working Python + Streamlit implementation. The supplied SmartBridge brief also mentions SQL/database storage, Tableau, Flask integration, Story scenes, documentation and a demonstration video. SQL/database, Tableau and Flask components are not implemented in this ZIP and should not be described as completed until they are actually built and tested.

## Map
The state map downloads a GeoJSON boundary file when the National Overview is opened, so an internet connection is required for that map. Other dashboard charts use the local dataset.
