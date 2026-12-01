@echo off
cd /d "%~dp0"
if not exist app.py (
  echo Aadhi ZIP Extract All kara.
  pause
  exit /b
)
python -m pip install streamlit pandas numpy plotly statsmodels
python -m streamlit run app.py
pause
