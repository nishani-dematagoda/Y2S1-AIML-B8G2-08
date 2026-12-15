# stroke-prediction-ml-project
Year 2 Semester 1 AI/ML group project exploring stroke prediction using machine learning techniques.
# Stroke Prediction Using Machine Learning

## Project Overview

This project focuses on developing a Machine Learning-based Stroke Prediction System using patient demographic information, medical history, clinical measurements, and lifestyle factors.

The main objective is to predict whether a patient has a stroke diagnosis using binary classification techniques (1 = Stroke, 0 = No Stroke).

This project was completed as a collaborative undergraduate group project for **IT2011 – Artificial Intelligence**, Year 02 Semester 01 (2026), at the Sri Lanka Institute of Information Technology (SLIIT).

**Project Group:** 2026-Y2-S1-MLB-B8G2-08

The project covers the complete Machine Learning workflow, including data preprocessing, exploratory data analysis (EDA), feature engineering, model development, hyperparameter tuning, and model evaluation.

## Project Objectives

- Prepare a clean and reliable dataset for Machine Learning.
- Perform data preprocessing and exploratory data analysis.
- Develop and train six different classification models.
- Optimize model performance through hyperparameter tuning.
- Compare models using appropriate evaluation metrics.
- Identify dataset limitations and consider ethical implications of healthcare prediction systems.

## Data Preprocessing Pipeline

The preprocessing pipeline consists of six sequential stages, with each group member responsible for a specific technique.

### 1. Data Cleaning & Missing-Value Handling (IT25101212 – Dematagoda D.D.N.L.)

- Identified missing values in the Symptoms column.
- Detected 2,500 records (16.7%) with missing symptom information.
- Replaced missing symptom values with the placeholder "No Symptoms".
- Verified the dataset for other missing values.
- Preserved all 15,000 records without removing incomplete rows.

### 2. Categorical Encoding (IT25100336 – Ranathunga R.A.T.B.)

- Converted categorical lifestyle variables into numerical representations.
- Applied ordinal encoding to Alcohol Intake (0–3).
- Encoded Smoking Status (0–2).
- Encoded Physical Activity levels (0–2).
- Prepared categorical features for Machine Learning algorithms.

### 3. Feature Engineering (IT25101573 – Iduwara L.W.A.P.)

- Extracted meaningful information from existing clinical variables.
- Separated Blood Pressure into Systolic and Diastolic values.
- Calculated Mean Arterial Pressure (MAP) and Pulse Pressure.
- Extracted HDL and LDL values from Cholesterol Levels.
- Calculated Cholesterol Ratio and Symptom Count.
- Created 15 engineered features to improve the representation of patient information.

### 4. Outlier Detection & Treatment (IT25102404 – Aashik M.R.M.)

- Identified potential outliers using the Interquartile Range (IQR) method.
- Examined unusual values in continuous numerical features.
- Distinguished clinically plausible extreme values from potential data errors.
- Retained clinically plausible outliers rather than automatically removing them.
- Removed zero records and documented the detected outliers.

### 5. Feature Scaling & Normalization (IT25103399 – Malshan M.K.T.)

- Applied Z-score standardization to numerical features.
- Integrated feature scaling into Machine Learning pipelines.
- Ensured numerical features were comparable across different scales.
- Used appropriate scaling to support distance-based algorithms and model training.

### 6. Feature Selection (IT25103145 – Jayalath W.M.N.)

- Identified non-predictive identifier columns.
- Removed Patient ID and Patient Name from the model features.
- Retained 15 engineered and encoded features.
- Prepared the final dataset for classification.

## Exploratory Data Analysis (EDA)

Exploratory Data Analysis was performed to understand the dataset and identify patterns in patient information.

Key findings:

- **Balanced Target Distribution:** 7,468 stroke cases (49.8%) and 7,532 non-stroke cases (50.2%).
- **Clinical Measurements:** Glucose, BMI, and blood pressure distributions showed considerable overlap between the two diagnosis groups.
- **Feature Engineering:** Derived features such as Cholesterol Ratio, MAP, and Pulse Pressure provided additional information.
- **Correlation Analysis:** Individual feature correlations with the target were weak, indicating limited predictive relationships.
- **Visualizations:** Correlation heatmaps, distribution plots, categorical comparisons, and other statistical visualizations were used.

## Machine Learning Models

Six classification algorithms were independently developed and evaluated by the group members.

| Model | Student ID | Responsible Member |
|---|---|---|
| Logistic Regression | IT25101212 | Dematagoda D.D.N.L. |
| Decision Tree | IT25100336 | Ranathunga R.A.T.B. |
| Random Forest | IT25101573 | Iduwara L.W.A.P. |
| K-Nearest Neighbors (KNN) | IT25102404 | Aashik M.R.M. |
| Gradient Boosting | IT25103399 | Malshan M.K.T. |
| Support Vector Machine (SVM) | IT25103145 | Jayalath W.M.N. |

### Model Evaluation

- Used a shared stratified 80:20 train-test split.
- Applied 5-fold stratified cross-validation.
- Used ROC-AUC as the primary hyperparameter optimization metric.
- Evaluated models using Accuracy, Precision, Recall, F1-Score, and ROC-AUC.
- Compared all six models using the same test dataset.

### Test Set Results

| Model | Accuracy | Precision | Recall | F1-Score | ROC-AUC |
|---|---:|---:|---:|---:|---:|
| Gradient Boosting | 0.509 | 0.508 | 0.492 | 0.500 | 0.505 |
| SVM (RBF) | 0.490 | 0.488 | 0.477 | 0.482 | 0.503 |
| Random Forest | 0.508 | 0.506 | 0.507 | 0.506 | 0.503 |
| Logistic Regression | 0.496 | 0.493 | 0.446 | 0.468 | 0.497 |
| KNN | 0.488 | 0.486 | 0.477 | 0.481 | 0.494 |
| Decision Tree | 0.488 | 0.486 | 0.516 | 0.501 | 0.486 |

**Important Finding:** All six models achieved performance close to random guessing. Gradient Boosting obtained the highest ROC-AUC of 0.505. The results highlight the importance of dataset quality and meaningful feature-target relationships in Machine Learning.

## Dataset Details

- **Dataset:** Stroke Prediction Dataset
- **Source:** Kaggle – Incribo Inc.
- **Total Records:** 15,000 patient records
- **Original Attributes:** 22
- **Final Selected Features:** 15 features + target
- **Target Variable:** Diagnosis
- **Classification:** Binary Classification (Stroke / No Stroke)

The dataset includes:

- Demographic information
- Medical history
- Hypertension and heart disease
- Lifestyle factors
- Blood glucose levels
- Body Mass Index (BMI)
- Blood pressure measurements
- Cholesterol levels
- Patient symptoms
- Stroke diagnosis

**Dataset Source:** https://www.kaggle.com/datasets/teamincribo/stroke-prediction

## Group Members & Roles

| Student ID | Name | Preprocessing Stage | ML Model |
|---|---|---|---|
| IT25101212 | Dematagoda D.D.N.L. | Data Cleaning & Missing-Value Handling | Logistic Regression |
| IT25100336 | Ranathunga R.A.T.B. | Categorical Encoding | Decision Tree |
| IT25101573 | Iduwara L.W.A.P. | Feature Engineering | Random Forest |
| IT25102404 | Aashik M.R.M. | Outlier Detection & Treatment | KNN |
| IT25103399 | Malshan M.K.T. | Feature Scaling & Normalization | Gradient Boosting |
| IT25103145 | Jayalath W.M.N. | Feature Selection | Support Vector Machine |

## My Individual Contribution

As a member of this group project, my responsibilities included:

**Data Cleaning & Missing-Value Handling**
- Identifying and handling missing values.
- Processing missing symptom information.
- Maintaining dataset consistency and quality.
- Preparing clean data for subsequent preprocessing stages.

**Logistic Regression Model Development**
- Developing the Logistic Regression classification model.
- Participating in model training and hyperparameter tuning.
- Evaluating the model using classification metrics.
- Contributing to the comparison and interpretation of model results.

## Project Files

The repository contains the following project resources:

```text
stroke-prediction-ml-project/
│
├── README.md
├── Stroke_Risk_Separate_6_Models_Select_Best.ipynb
├── train_export.py
├── backend_api.py
├── app.js
├── index.html
├── styles.css
├── requirements.txt
├── start_app.bat
├── stroke_prediction_dataset.csv
│
└── results/
    └── Model outputs and results
```

## How to Run the Project

### 1. Install Dependencies

Open a terminal in the project folder and run:

```bash
pip install -r requirements.txt
```

### 2. Run the Machine Learning Notebook

Open the notebook using Jupyter:

```bash
jupyter notebook Stroke_Risk_Separate_6_Models_Select_Best.ipynb
```

Run the notebook cells to explore model development and evaluation.

### 3. Train and Export the Model

Run:

```bash
python train_export.py
```

The model artifact is generated at:

```text
results/best_stroke_model.pkl
```

### 4. Start the Backend API

Run:

```bash
python backend_api.py
```

### 5. Start the Frontend Application

Open another terminal in the project folder and run:

```bash
python -m http.server 5501
```

Open the following address in your browser:

```text
http://127.0.0.1:5501
```

**For Windows users:** The `start_app.bat` file can be used to launch the backend and frontend.

## Limitations & Ethical Considerations

- The models achieved near-chance predictive performance on the available dataset.
- The dataset's balanced target distribution and limited feature-target relationships require further investigation.
- The model is an academic prototype and must not be used for real medical diagnosis or clinical decision-making.
- Any future healthcare application requires reliable real-world data, proper validation, privacy protection, and clinical supervision.

The project demonstrates the importance of data quality, preprocessing, model evaluation, collaboration, and ethical considerations throughout the Machine Learning development process.

## Technologies & Tools Used

- Python
- Jupyter Notebook
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Scikit-learn
- Flask
- HTML
- CSS
- JavaScript
- GitHub

## Academic Information

**University:** Sri Lanka Institute of Information Technology (SLIIT)  
**Degree:** BSc (Hons) in Information Technology – Specialization in Data Science  
**Academic Year:** Year 02, Semester 01 (2026)  
**Module:** IT2011 – Artificial Intelligence  
**Project:** Stroke Prediction Using Machine Learning  
**Group ID:** 2026-Y2-S1-MLB-B8G2-08

---

*This project was developed collaboratively as part of an undergraduate academic assessment at SLIIT.*
