# Product Quality Defect Prediction System
![Python](https://img.shields.io/badge/Python-3.14-blue)

![Machine Learning](https://img.shields.io/badge/Machine%20Learning-Random%20Forest-green)

![Status](https://img.shields.io/badge/Status-Completed-brightgreen)

## Project Overview

This project uses Machine Learning to predict whether an industrial machine is likely to fail based on operational parameters such as temperature, rotational speed, torque, and tool wear.

The objective is to help manufacturing industries identify potential failures early and improve quality control by enabling predictive maintenance.

---

## Problem Statement

Unexpected machine failures can lead to:

* Production downtime
* Increased maintenance costs
* Reduced product quality
* Operational inefficiencies

This project predicts machine failures using machine operating conditions before a breakdown occurs.

---

## Dataset

**Dataset Used:** AI4I 2020 Predictive Maintenance Dataset

### Features Used

| Feature                 | Description                          |
| ----------------------- | ------------------------------------ |
| Type                    | Product Type (L, M, H)               |
| Air Temperature [K]     | Ambient air temperature              |
| Process Temperature [K] | Process temperature during operation |
| Rotational Speed [rpm]  | Machine rotational speed             |
| Torque [Nm]             | Applied torque                       |
| Tool Wear [min]         | Tool wear time                       |

### Target Variable

| Value | Meaning         |
| ----- | --------------- |
| 0     | No Failure      |
| 1     | Machine Failure |

Dataset Size:

* Records: 10,000
* Features Used: 6
* Target Variable: Machine Failure

---

## Technologies Used

* Python
* Pandas
* NumPy
* Matplotlib
* Scikit-Learn
* Joblib
* PyCharm

---

## Project Workflow

### 1. Data Collection

Loaded the AI4I 2020 Predictive Maintenance Dataset.

### 2. Data Preprocessing

* Removed unnecessary columns:

  * UDI
  * Product ID
* Converted Product Type into numerical values using Label Encoding.
* Checked for missing values.

### 3. Exploratory Data Analysis

Analyzed:

* Machine failure distribution
* Feature importance
* Data quality

### 4. Model Training

Algorithm used:

**Random Forest Classifier**

### 5. Model Evaluation

Evaluated performance using:

* Accuracy
* Precision
* Recall
* F1 Score
* Confusion Matrix

### 6. Prediction System

Built an interactive prediction tool that allows users to enter machine parameters and predict whether a failure is likely to occur.

---

## Results
## Visualizations

### Machine Failure Distribution

![Machine Failure Distribution](graphs/failure_distribution.png)

### Feature Importance Analysis

![Feature Importance](graphs/feature_importance.png)
### Model Accuracy

**98.4%**

### Confusion Matrix

| Actual            | Predicted | Count |
| ----------------- | --------- | ----- |
| Normal → Normal   | 1932      |       |
| Normal → Failure  | 7         |       |
| Failure → Normal  | 25        |       |
| Failure → Failure | 36        |       |

### Classification Metrics

| Metric    | Value |
| --------- | ----- |
| Accuracy  | 98.4% |
| Precision | 84%   |
| Recall    | 59%   |
| F1 Score  | 69%   |

---

## Key Insights

Feature Importance Analysis revealed:

| Rank | Feature             | Importance |
| ---- | ------------------- | ---------- |
| 1    | Torque              | 30.1%      |
| 2    | Rotational Speed    | 23.1%      |
| 3    | Tool Wear           | 16.8%      |
| 4    | Air Temperature     | 14.4%      |
| 5    | Process Temperature | 12.9%      |
| 6    | Type                | 2.8%       |

### Business Insight

The analysis indicates that Torque and Rotational Speed are the strongest indicators of machine failure. Monitoring these parameters can help organizations reduce equipment breakdowns and improve product quality.

---

## Project Structure

```text
Product_Quality_Defect_Prediction/
│
├── dataset/
│   └── ai4i2020.csv
│
├── graphs/
│   └── feature_importance.png
│
├── reports/
│
├── machine_failure_model.pkl
│
├── main.py
│
├── predict.py
│
└── README.md
```

---

## How to Run

### Install Dependencies

```bash
pip install pandas numpy matplotlib scikit-learn joblib
```

### Train the Model

```bash
python main.py
```

### Run Prediction Tool

```bash
python predict.py
```

### Example Input

```text
Type: 1
Air Temperature: 298
Process Temperature: 308
RPM: 1500
Torque: 40
Tool Wear: 20
```

### Example Output

```text
No Machine Failure Predicted
```

---

## Future Improvements

* Streamlit Web Dashboard
* Real-Time Sensor Data Integration
* Advanced Predictive Maintenance Analytics
* Model Comparison (XGBoost, SVM, Logistic Regression)
* Cloud Deployment

---

## Author

**Rohit Kumar**

B.Tech Computer Science Engineering

Quantum University, Roorkee

---

## Resume Description

Developed a Machine Learning-based Product Quality Defect Prediction System using Python and Scikit-Learn. Performed data preprocessing, exploratory data analysis, feature importance analysis, and predictive modeling on industrial machine data. Built a Random Forest model achieving 98.4% accuracy and created an interactive prediction system for machine failure forecasting.
