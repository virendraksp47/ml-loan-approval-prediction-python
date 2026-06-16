# 🏦 Loan Approval Prediction System

An end-to-end Machine Learning web application that predicts whether a loan application will be approved based on applicant details. The project utilizes **Logistic Regression**, extensive **Data Cleaning**, **Exploratory Data Analysis (EDA)**, **Bivariate Analysis**, and **Feature Engineering**. The application is developed using **Flask**, designed with **HTML/CSS**, containerized using **Docker**, and deployed as a live web application.

---

## 🚀 Live Demo

🔗 **Live Application:** https://ml-loan-approval-prediction-python.onrender.com/

---

## 📌 Project Overview

Financial institutions receive numerous loan applications daily. This project automates the loan approval prediction process using machine learning techniques to assist decision-making based on applicant information.

### Key Objectives

* Predict loan approval status accurately.
* Automate manual screening processes.
* Provide real-time predictions through a web interface.
* Deploy the solution using Docker containers.

---

## ✨ Features

* Data Cleaning and Preprocessing
* Exploratory Data Analysis (EDA)
* Bivariate Analysis
* Feature Engineering
* Logistic Regression Model
* Real-Time Prediction
* Flask Backend
* HTML/CSS Frontend
* Dockerized Deployment
* Live Web Application

---

## 🛠️ Tech Stack

| Technology   | Purpose               |
| ------------ | --------------------- |
| Python       | Programming Language  |
| Pandas       | Data Processing       |
| NumPy        | Numerical Computation |
| Scikit-Learn | Machine Learning      |
| Matplotlib   | Visualization         |
| Seaborn      | Data Analysis         |
| Flask        | Backend Framework     |
| HTML5        | Frontend Development  |
| CSS3         | Styling               |
| Docker       | Containerization      |
| Git & GitHub | Version Control       |

---

## 📊 Dataset Features

The model uses the following applicant information:

* Gender
* Married
* Dependents
* Education
* Self Employed
* Applicant Income
* Coapplicant Income
* Loan Amount
* Loan Amount Term
* Credit History
* Property Area

### Target Variable

* Loan Status (Approved / Rejected)

---

## 🔍 Exploratory Data Analysis

Performed detailed analysis including:

* Univariate Analysis
* Bivariate Analysis
* Correlation Analysis
* Feature Relationship Analysis
* Data Visualization

The analysis helped identify key factors influencing loan approval decisions.

---

## ⚙️ Data Preprocessing & Feature Engineering

### Data Cleaning

* Missing Value Handling
* Duplicate Removal
* Data Validation

### Feature Engineering

* Income Aggregation
* Categorical Encoding
* Feature Transformation
* Feature Selection

### Data Preparation

* Label Encoding
* Train-Test Split
* Feature Scaling

---

## 🤖 Machine Learning Model

### Algorithm Used

**Logistic Regression**

### Why Logistic Regression?

* Efficient for Binary Classification
* Fast Training Time
* Easy Interpretation
* Strong Baseline Performance

### Model Performance

| Metric    | Score |
| --------- | ----- |
| Accuracy  | 91%   |
| Precision | 90%   |
| Recall    | 89%   |
| F1-Score  | 89%   |

---

## 🌐 Web Application

The trained machine learning model is integrated into a Flask web application.

### User Workflow

1. Enter applicant information.
2. Submit the prediction request.
3. Model processes the data.
4. Loan approval result is displayed instantly.

---

## 🐳 Docker Deployment

### Build Docker Image

```bash
docker build -t loan-approval-prediction .
```

### Run Docker Container

```bash
docker run -p 5000:5000 loan-approval-prediction
```

### Access Application

```bash
http://localhost:5000
```

---

## 📂 Project Structure

```bash
Loan-Approval-Prediction/
│
├── dataset/
│   └── loan_data.csv
│
├── model/
│   ├── model.pkl
│   └── scaler.pkl
│
├── templates/
│   └── index.html
│
├── static/
│   └── style.css
│
├── app.py
├── Dockerfile
├── requirements.txt
├── README.md
└── .gitignore
```

---

## ▶️ Installation

### Clone Repository

```bash
git clone https://github.com/yourusername/Loan-Approval-Prediction.git
cd Loan-Approval-Prediction
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

### Run Flask Application

```bash
python app.py
```

---

## 📈 Results

* Successfully built a machine learning model with **91% accuracy**.
* Developed a Flask-based web application.
* Implemented data cleaning, EDA, bivariate analysis, and feature engineering.
* Containerized the application using Docker.
* Deployed the project for real-time loan approval prediction.

---

## 🔮 Future Enhancements

* Hyperparameter Tuning
* Advanced Machine Learning Models
* Cloud Deployment (AWS/Azure/GCP)
* Explainable AI (SHAP)
* User Authentication
* REST API Integration

---

## 👨‍💻 Author

Virendra Kashyap

Data Science | Machine Learning | Python | Flask | Docker

---

## ⭐ If you found this project useful, please consider giving it a star on GitHub!
