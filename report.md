# Task 12 - Binary Classification Report

## 1. Project Objective

The objective of this project is to build a production-grade binary classification model with calibrated probabilities, threshold optimization, fairness analysis, and deployment capabilities.

---

## 2. Dataset

Dataset Used: Titanic Dataset

Target Variable:

- Survived
  - 0 = Not Survived
  - 1 = Survived

Features Used:

- Pclass
- Sex
- Age
- Fare
- SibSp
- Parch
- Embarked

---

## 3. Data Preprocessing

The following preprocessing steps were performed:

- Missing value handling
- Label encoding
- Feature selection
- Feature scaling using StandardScaler
- Train-test split

---

## 4. Models Used

The following machine learning models were implemented:

- Logistic Regression
- Random Forest
- Gradient Boosting

---

## 5. Ensemble Learning

Soft Voting Ensemble was implemented using:

- Logistic Regression
- Random Forest
- Gradient Boosting

---

## 6. Probability Calibration

Probability calibration was performed using:

- CalibratedClassifierCV
- Isotonic Calibration

This ensures that predicted probabilities better represent actual outcomes.

---

## 7. Threshold Optimization

Threshold optimization was performed by testing multiple thresholds and selecting the threshold with the best F1 score.

---

## 8. Evaluation Metrics

The following metrics were evaluated:

- Accuracy
- Precision
- Recall
- F1 Score
- ROC AUC

---

## 9. Additional Analysis

Additional evaluation included:

- Confusion Matrix
- ROC Curve
- Calibration Curve
- Cross Validation
- Segment Fairness Analysis

---

## 10. Model Deployment

The final model was deployed using FastAPI.

API endpoints:

- GET /
- POST /predict

Swagger documentation:

- http://127.0.0.1:8000/docs

---

## 11. Conclusion

This project successfully implemented a production-grade binary classification system with:

- Ensemble Learning
- Probability Calibration
- Threshold Optimization
- Segment Fairness
- FastAPI Deployment
- Production-ready model serving
