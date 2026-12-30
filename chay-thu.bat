@echo off
cd /d "%~dp0"
if not exist .venv\Scripts\streamlit.exe (
  echo Dang cai lan dau, cho vai phut...
  py -m venv .venv || python -m venv .venv
  .venv\Scripts\python -m pip install -q -r requirements.txt
)
.venv\Scripts\python -m streamlit run app.py %*
pause
