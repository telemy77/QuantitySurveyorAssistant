import subprocess
import sys
import os

os.chdir(r"C:\QuantitySurveyorAssistant")

print("Installing dependencies...")
packages = ["streamlit==1.28.1", "openai==1.3.5", "python-dotenv==1.0.0"]

for package in packages:
    print(f"Installing {package}...")
    result = subprocess.run([sys.executable, "-m", "pip", "install", package, "-q"], 
                          capture_output=True, text=True)
    if result.returncode != 0:
        print(f"Error installing {package}:")
        print(result.stderr)
    else:
        print(f"✓ {package} installed")

print("\nStarting Streamlit app...")
subprocess.run([sys.executable, "-m", "streamlit", "run", "app.py"])
