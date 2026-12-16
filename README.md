# 🧠 Stroke Risk Prediction Using Machine Learning

## Project Overview

This project was developed as part of **IT2011 – Artificial Intelligence and Machine Learning**, Year 2 Semester 1 (2026), at the Sri Lanka Institute of Information Technology (SLIIT).

The project focuses on predicting stroke diagnosis using machine learning techniques based on demographic, clinical and lifestyle-related features.

The workflow includes data preprocessing, exploratory data analysis (EDA), feature engineering, model training, hyperparameter tuning and performance evaluation.

**Project Details:**
- Institution: Sri Lanka Institute of Information Technology (SLIIT)
- Module: IT2011 – Artificial Intelligence
- Academic Year: 2026
- Year/Semester: Year 2, Semester 1
- Batch: WD.IT.08.02
- Group: 2026-Y2-S1-MLB-B8G2-08
- Project Title: Stroke Prediction Model
- Group Members: 6

## Dataset Details

**Dataset Name:** Stroke Prediction Dataset

**Dataset Source:** [Kaggle – Stroke Prediction Dataset](https://www.kaggle.com/datasets/teamincribo/stroke-prediction)

- Total Records: 15,000
- Raw Attributes: 22
- Final Features: 15
- Target Variable: Diagnosis
- Classification: Binary Classification
- 0 = No Stroke
- 1 = Stroke

## Data Preprocessing Pipeline

The project follows six preprocessing stages, with each stage assigned to a group member.

### 1. Handling Missing Data (IT25101212 – Dematagoda D.D.N.L.)

Identified missing values and incomplete records. Handled missing information using appropriate techniques, including filling missing symptom records with the placeholder "No Symptoms".

### 2. Categorical Encoding (IT25100336 – Ranathunga R.A.T.B.)

Converted categorical variables into numerical representations using appropriate encoding techniques to make the dataset suitable for machine learning algorithms.

### 3. Feature Engineering (IT25101573 – Iduwara L.W.A.P.)

Created new meaningful features from existing variables, including blood pressure measurements, Mean Arterial Pressure (MAP), Pulse Pressure, cholesterol ratio and symptom count.

### 4. Outlier Detection & Treatment (IT25102404 – Aashik M.R.M.)

Identified extreme values using the Interquartile Range (IQR) method. Examined outliers and retained clinically plausible values without unnecessarily removing records.

### 5. Feature Scaling & Normalization (IT25103399 – Malshan M.K.T.)

Applied StandardScaler to numerical features to ensure comparable feature scales during machine learning model training.

### 6. Feature Selection (IT25103145 – Jayalath W.M.N.)

Removed unnecessary identifiers such as Patient ID and Patient Name and selected the final 15 relevant features for model development.

## Machine Learning Models

Six classification algorithms were implemented:

1. Logistic Regression
2. Decision Tree
3. Random Forest
4. Support Vector Machine (SVM)
5. K-Nearest Neighbors (KNN)
6. Gradient Boosting

## Model Evaluation

The models were evaluated using:

- Accuracy
- Precision
- Recall
- F1-Score
- ROC-AUC

The models were compared using a common 80/20 training and testing split, with 5-fold stratified cross-validation and GridSearchCV for hyperparameter optimization.

**Important Result:** The preliminary evaluation showed performance close to chance level. Further investigation is required before considering these models reliable for stroke prediction.

## Technologies Used

Python, Pandas, NumPy, Scikit-learn, Matplotlib, Seaborn, Flask, HTML, CSS, JavaScript, Jupyter Notebook and GitHub.

## Group Members & Roles

| Student ID | Name | Assigned Role |
|---|---|---|
| IT25101212 | Dematagoda D.D.N.L. | Handling Missing Data |
| IT25100336 | Ranathunga R.A.T.B. | Categorical Encoding |
| IT25101573 | Iduwara L.W.A.P. | Feature Engineering |
| IT25102404 | Aashik M.R.M. | Outlier Detection & Treatment |
| IT25103399 | Malshan M.K.T. | Feature Scaling & Normalization |
| IT25103145 | Jayalath W.M.N. | Feature Selection |

## Conclusion

This project demonstrates a complete machine learning workflow for stroke prediction, covering data preprocessing, exploratory data analysis, feature engineering, six classification models and performance evaluation.

The project also highlights the importance of data quality, feature selection and model evaluation in developing machine learning applications.

**Medical Disclaimer:** This is an academic prototype using synthetic patient data. It is not clinically validated and must not be used for real-world medical diagnosis or treatment decisions.

---

**Developed as a Year 2 Semester 1 AI/ML Group Project**

**Sri Lanka Institute of Information Technology (SLIIT)**
