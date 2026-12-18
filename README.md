
# 🛡️ NetGuard AI

### Network Intrusion Detection using Machine Learning

![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Streamlit](https://img.shields.io/badge/Streamlit-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white)
![Scikit Learn](https://img.shields.io/badge/Scikit_Learn-F7931E?style=for-the-badge&logo=scikitlearn&logoColor=white)
![Pandas](https://img.shields.io/badge/Pandas-150458?style=for-the-badge&logo=pandas&logoColor=white)
![NumPy](https://img.shields.io/badge/NumPy-013243?style=for-the-badge&logo=numpy&logoColor=white)

## 📌 Project Overview

NetGuard AI is a Machine Learning-based network intrusion detection prototype that classifies network connections as **Normal** or **Suspicious** using a Hard Voting Ensemble.

The project combines three supervised learning algorithms to compare predictions, identify model disagreements, and support human decision-making through an interactive Streamlit dashboard.

Developed as part of Machine Learning Case Study 108 — Voting Ensemble for Network Intrusion Detection.

---

## ✨ Key Features

- Interactive Streamlit dashboard
- Binary classification of network connections
- Hard Voting Ensemble using three ML algorithms
- Individual model predictions
- Majority voting and final classification
- Model disagreement detection
- Human review recommendations
- Model performance comparison
- Saved and reusable trained model

---

## 🧠 Machine Learning Algorithms

| Algorithm | Purpose |
|---|---|
| Logistic Regression | Probability-based classification |
| K-Nearest Neighbors | Similarity-based classification |
| Decision Tree | Condition-based classification |
| Voting Classifier | Combines individual model predictions |

The ensemble uses Hard Voting, where each model contributes one vote and the majority determines the final prediction.

---

## 📊 Dataset

The project uses a synthetic dataset containing 1,000 network connection records.

| Feature | Description |
|---|---|
| Duration | Duration of the network connection |
| Bytes Sent | Amount of outgoing data |
| Bytes Received | Amount of incoming data |
| Failed Logins | Number of unsuccessful login attempts |
| Connections per Minute | Frequency of network connections |

### Dataset Distribution

- Normal connections: 491
- Suspicious connections: 509
- Training records: 800
- Testing records: 200
- Train-test split: 80:20

Target labels:

- `0` — Normal
- `1` — Suspicious

---

## ⚙️ Project Workflow

```mermaid
flowchart TD
    A[Network Connection Dataset] --> B[Data Preprocessing]
    B --> C[Train-Test Split]
    C --> D[Logistic Regression]
    C --> E[K-Nearest Neighbors]
    C --> F[Decision Tree]
    D --> G[Hard Voting Ensemble]
    E --> G
    F --> G
    G --> H[Final Classification]
    H --> I[Streamlit Dashboard]
    I --> J[Human Review if Required]
```

---

## 📈 Model Performance

| Model | Accuracy | Precision | Recall | F1 Score |
|---|---:|---:|---:|---:|
| Logistic Regression | 87.0% | 88.8% | 85.3% | 87.0% |
| K-Nearest Neighbors | 84.0% | 85.0% | 83.3% | 84.2% |
| Decision Tree | 84.5% | 88.2% | 80.4% | 84.1% |
| Voting Ensemble | 85.5% | 88.4% | 82.4% | 85.3% |

### Ensemble Results

- Accuracy: 85.5%
- Correct predictions: 171 out of 200
- Incorrect predictions: 29 out of 200
- Model disagreements: 26
- Disagreement rate: 13%

Logistic Regression achieved the highest individual accuracy. The ensemble demonstrates majority voting and disagreement analysis rather than guaranteeing improved accuracy.

### Confusion Matrix

| Actual / Predicted | Normal | Suspicious |
|---|---:|---:|
| Normal | 87 | 11 |
| Suspicious | 18 | 84 |

---

## 🖥️ Application Screenshots

### Normal Connection Prediction

![Normal Prediction](output%20ss/Test_1_Normal_Connection.png)

### Suspicious Connection Prediction

![Suspicious Prediction](output%20ss/Test_2_Suspicious_Connection.png)

### Model Disagreement

![Model Disagreement](output%20ss/Test_3_Model_Disagreement.png)

### Model Performance

![Model Performance](output%20ss/Test_4_Model_Performance.png)

### Accuracy Comparison

![Accuracy Comparison](output%20ss/Test_5C_Accuracy_Graph.png)

---

## 🛠️ Technology Stack

| Technology | Usage |
|---|---|
| Python | Core programming language |
| Scikit-learn | Machine Learning algorithms |
| Pandas | Data manipulation |
| NumPy | Numerical operations |
| Matplotlib | Data visualization |
| Streamlit | Interactive web application |
| Joblib | Model serialization |
| Jupyter Notebook | Model training and evaluation |
| Git & GitHub | Version control |

---

## 📁 Project Structure

```text
NetGuard_AI/
├── app.py
├── network_intrusion_detection.ipynb
├── network_connections.csv
├── voting_model.pkl
├── metrics.csv
├── disagreements.csv
├── network_security_report.pdf
├── requirements.txt
├── README.md
├── .gitignore
└── output ss/
```

---

## 🚀 Installation and Setup

Python 3.11 or 3.12 is recommended.

### 1. Clone the repository

```bash
git clone https://github.com/rimam02/NetGuard-AI_ML-CS.git
cd NetGuard-AI_ML-CS
```

### 2. Create a virtual environment

```bash
python3 -m venv .venv
```

### 3. Activate the environment

macOS / Linux:

```bash
source .venv/bin/activate
```

Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

### 4. Install dependencies

```bash
python -m pip install -r requirements.txt
```

### 5. Run the application

```bash
python -m streamlit run app.py
```

Open the application at:

http://localhost:8501

### Retrain the model

```bash
python -m jupyter notebook
```

Open `network_intrusion_detection.ipynb` and execute all cells.

---

## ⚠️ Limitations

- Uses synthetic network data.
- Limited to 1,000 records and five input features.
- Does not monitor live network traffic.
- Classification is limited to Normal and Suspicious.
- Incorrect predictions are possible.
- Human verification is required for uncertain predictions.

---

## 🔮 Future Scope

- Integration with real-world network datasets
- Real-time network monitoring
- Weighted voting ensemble
- Hyperparameter optimization
- K-Fold Cross-Validation
- Multiclass intrusion classification

---

## 🎯 Learning Outcomes

- Supervised Machine Learning
- Binary Classification
- Exploratory Data Analysis
- Feature Scaling
- Ensemble Learning
- Model Evaluation
- Model Serialization
- Streamlit Application Development
- Git and GitHub Version Control

---

## 📄 Disclaimer

This project is an educational Machine Learning prototype trained on synthetic data. It is not intended to replace production-grade network security systems.

---

## 👩‍💻 Developer

Developed as a Machine Learning academic project.

⭐ If you find this project useful, consider starring the repository.
