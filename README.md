# Customer Churn Prediction System

## Project Overview

This project uses machine learning to predict whether a telecom
customer is likely to discontinue the service. It also helps
identify important factors related to customer churn.

## Dataset

- Dataset: IBM Telco Customer Churn
- Total records: 7043
- Total columns: 21
- Target variable: Churn
- Usage: Educational internship assessment

Source:
https://github.com/IBM/telco-customer-churn-on-icp4d

## Technologies Used

- Python 3.12
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Scikit-learn 1.5.1
- Joblib
- Jupyter Notebook
- Streamlit

## Machine Learning Models

1. Logistic Regression
2. Random Forest

## Model Performance

| Metric | Logistic Regression | Random Forest |
|---|---:|---:|
| Accuracy | 73.53% | 75.37% |
| Precision | 50.09% | 52.53% |
| Recall | 78.07% | 74.87% |
| F1 Score | 61.02% | 61.74% |
| ROC-AUC | 0.8407 | 0.8399 |

Random Forest was selected based on its slightly higher
cross-validation F1-score.

## Installation

Install the required libraries:

```bash
python -m pip install -r requirements.txt
```

## How to Run

1. Open Customer_Churn_Analysis.ipynb.
2. Run all notebook cells in order to analyze the dataset
   and train the models.
3. Open the terminal in the project folder.
4. Run the following command:

```bash
python -m streamlit run app.py
```

5. Enter customer details and click Predict Churn.

## Limitations

The prediction is an estimate, not a guarantee.
The model may generate incorrect predictions.
Human review is required before business decisions.

## AI Assistance

ChatGPT was used to assist with coding, debugging,
documentation and understanding machine learning concepts.

## Author

Mahesh Kshirsagar

AIML Internship Assessment - DevTech IT Solution
