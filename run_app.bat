@echo off
cd /d C:\QuantitySurveyorAssistant
echo Installing dependencies...
"C:\Program Files\Python311\Scripts\pip.exe" install streamlit==1.28.1 openai==1.3.5 python-dotenv==1.0.0 --quiet
echo Dependencies installed. Starting Streamlit app...
"C:\Program Files\Python311\python.exe" -m streamlit run app.py
pause
