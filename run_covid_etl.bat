@echo off
REM Activate Python virtual environment
E:\PySpark_Projects\covid_etl\venv\Scripts\activate.bat

REM Run your ETL scripts
python E:\PySpark_Projects\covid_etl\extract_data.py
python E:\PySpark_Projects\covid_etl\transform.py
python E:\PySpark_Projects\covid_etl\load_data.py

REM Deactivate environment (optional)
deactivate
