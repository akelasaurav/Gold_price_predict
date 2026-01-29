# 🟡 Gold Price Prediction using Machine Learning

## 📌 Project Overview

The **Gold Price Prediction Project** is an end-to-end Machine Learning solution designed to predict gold prices based on key financial and macroeconomic indicators.  
The project follows the complete Machine Learning lifecycle, including data preprocessing, feature engineering, model training, evaluation, and deployment.

A trained **Random Forest Regressor** model is deployed using **Streamlit**, allowing users to input financial indicators and get real-time gold price predictions.

---

## 🎯 Problem Statement

Gold prices are influenced by multiple economic and market factors such as currency exchange rates, stock market trends, and commodity prices.  
Analyzing these relationships manually is complex and inefficient.

**Objective:**  
To build a Machine Learning model that accurately predicts gold prices using historical financial indicators and deploy it as an interactive web application.

---

## 🧠 Approach Used

1. **Data Collection & Understanding**
   - Historical gold price data combined with relevant financial indicators.
   - Exploratory Data Analysis (EDA) to understand trends and correlations.

2. **Data Preprocessing**
   - Handling missing values.
   - Feature scaling using `StandardScaler`.
   - Ensuring feature name and order consistency between training and inference.

3. **Model Building**
   - Tested multiple regression algorithms.
   - Selected **Random Forest Regressor** based on performance.

4. **Model Evaluation**
   - Evaluated using:
     - R² Score
     - Mean Squared Error (MSE)
     - Root Mean Squared Error (RMSE)

5. **Deployment**
   - Model and scaler saved using `joblib`.
   - Streamlit app created for prediction.
   - Version-controlled using GitHub.

---

## 📊 Dataset Description

- The dataset contains historical financial and commodity market data.
- All features are numerical and time-series based.
- Data captures macroeconomic and market behavior affecting gold prices.

**Target Variable:**  
- Gold Price

---

## 🔍 Feature Description and Contribution

| Feature | Description | Contribution |
|-------|-------------|-------------|
| **EUR/USD** | Euro to US Dollar exchange rate | Indicates USD strength; gold often moves inversely |
| **SPX** | S&P 500 stock market index | Reflects market sentiment and risk appetite |
| **USO** | Crude oil price ETF | Represents inflationary pressure |
| **SLV** | Silver price ETF | Closely correlated with gold |

---

## 🔗 Feature Relationship Summary

- **Gold vs EUR/USD:**  
  Inverse relationship — weaker USD generally increases gold prices.

- **Gold vs SPX:**  
  Negative correlation — investors shift to gold during market uncertainty.

- **Gold vs USO:**  
  Positive correlation — higher oil prices often indicate inflation.

- **Gold vs SLV:**  
  Strong positive correlation — both are precious metals affected by similar factors.

These relationships help the model learn complex non-linear patterns.

---

## 🛠️ Tech Stack

- **Programming Language:** Python  
- **Libraries:**  
  - pandas  
  - numpy  
  - scikit-learn  
  - joblib  
  - matplotlib  
  - seaborn  
- **Web Framework:** Streamlit  
- **Version Control:** Git & GitHub  

---
