# NetGuard AI — Case Study 108
Offline educational classification using synthetic data. Python 3.11 or 3.12 recommended.

## Run
Extract the ZIP, open the NetGuard_AI folder in VS Code, then open a terminal in that folder.

macOS/Linux:
```
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python -m streamlit run app.py
```
Windows PowerShell:
```
py -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m streamlit run app.py
```
Open the local URL printed in the terminal (usually http://localhost:8501). Stop with Ctrl+C.
The model is already trained. To reproduce training, run `python -m jupyter notebook` in the activated environment and open network_intrusion_detection.ipynb; run all cells from the project directory. On Windows use the virtual environment Python path shown above.

## Files
The notebook generates the CSV, trains the three estimators in a hard voting classifier, evaluates on 200 held-out rows, exports metrics and disagreements, and saves the model. The app loads that model and displays individual votes and the final result. Labels: 0 normal, 1 suspicious. The PDF summarizes actual results. No live network access is used.
