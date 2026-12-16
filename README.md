# Stroke Risk Prediction – AI/ML Group Project

**A Machine Learning Approach to Stroke Risk Classification**

![Python](https://img.shields.io/badge/Python-3.x-blue)
![Machine Learning](https://img.shields.io/badge/Machine%20Learning-Scikit--learn-orange)
![Project](https://img.shields.io/badge/Project-Academic-green)
![Institution](https://img.shields.io/badge/Institution-SLIIT-red)

## 1. Project Overview

This project was developed as part of **IT2011 – Artificial Intelligence and Machine Learning**, Year 2 Semester 1 (2026), at the Sri Lanka Institute of Information Technology (SLIIT).

The main objective is to develop and evaluate machine learning classification models to predict stroke diagnosis using clinical, demographic, and lifestyle-related features.

The project implements a complete machine learning workflow, including data cleaning, preprocessing, feature engineering, exploratory data analysis (EDA), model training, hyperparameter tuning, and model evaluation.

**Academic Project Details**

- Institution: Sri Lanka Institute of Information Technology (SLIIT)
- Module: IT2011 – Artificial Intelligence and Machine Learning
- Academic Year: 2026
- Year/Semester: Year 2, Semester 1
- Batch: WD.IT.08.02
- Group: 2026-Y2-S1-MLB-B8G2-08
- Project Title: Stroke Prediction Model
- Group Members: 6

> **Important Medical Disclaimer:** This is an academic machine learning prototype, not a clinically validated medical device. The model must not be used for medical diagnosis, patient screening, treatment decisions, or clinical risk assessment. The evaluation results are close to chance-level performance.

## 2. Problem Statement

Stroke is a serious medical condition that can lead to long-term disability and death.

The purpose of this project is to investigate whether machine learning algorithms can classify stroke diagnosis using patient-related information.

The classification problem is defined as:

- 1 = Stroke
- 0 = No Stroke

The project explores whether demographic information, medical history, clinical measurements, and lifestyle factors contain sufficient predictive information for stroke classification.

## 3. Project Objectives

The main objectives are:

1. Perform data cleaning and preprocessing.
2. Handle missing and invalid data.
3. Apply categorical encoding and feature engineering.
4. Perform exploratory data analysis.
5. Develop six different machine learning classification models.
6. Apply hyperparameter tuning to improve model performance.
7. Compare the models using appropriate evaluation metrics.
8. Identify limitations and potential improvements.
9. Consider ethical issues associated with medical machine learning applications.

## 4. Dataset Description

The dataset was obtained from Kaggle and published by Incribo Inc.

**Dataset Name:** Stroke Prediction Dataset

**Original Dataset Source:**

https://www.kaggle.com/datasets/teamincribo/stroke-prediction

### Dataset Information

- Total records: 15,000
- Raw attributes: 22
- Final features: 15
- Target variable: Diagnosis
- Classification type: Binary classification

### Target Distribution

| Diagnosis | Number of Records | Percentage |
|---|---:|---:|
| No Stroke (0) | 7,532 | 50.2% |
| Stroke (1) | 7,468 | 49.8% |
| Total | 15,000 | 100% |

### Main Dataset Features

The dataset includes:

- Age
- Gender
- Hypertension
- Heart Disease
- Marital Status
- Work Type
- Residence Type
- Average Glucose Level
- Body Mass Index (BMI)
- Smoking Status
- Alcohol Intake
- Physical Activity
- Stroke History
- Family History of Stroke
- Dietary Habits
- Stress Levels
- Blood Pressure Levels
- Cholesterol Levels
- Symptoms

**Dataset Quality Note:** The nearly balanced target distribution and weak feature-target relationships raise questions about the dataset's predictive value. The project report identifies synthetic data generation as a possibility, but this has not been independently verified.

**Dataset Licence:** Refer to the original Kaggle dataset page for licensing and redistribution conditions. Verify permission before publicly redistributing the CSV file.

## 5. Data Preprocessing

The project implemented six sequential preprocessing stages. Each group member was responsible for one stage.

| Stage | Technique | Purpose |
|---|---|---|
| 1 | Missing Value Handling | Handle missing and invalid data |
| 2 | Categorical Encoding | Convert categorical values into numerical representations |
| 3 | Feature Engineering | Extract meaningful features from existing data |
| 4 | Outlier Detection | Identify and assess extreme values |
| 5 | Feature Scaling | Standardize numerical features |
| 6 | Feature Selection | Remove unnecessary identifiers and select useful features |

### 5.1 Missing Value Handling

- Identified missing values in the Symptoms column.
- Filled 2,500 missing symptom records using the placeholder "No Symptoms".
- Retained all 15,000 records.
- Verified that no missing values remained.

### 5.2 Categorical Encoding

Ordinal encoding was applied to selected categorical features:

- Alcohol Intake
- Smoking Status
- Physical Activity

This enabled machine learning algorithms to process categorical information numerically.

### 5.3 Feature Engineering

New features were extracted from existing dataset columns.

Examples include:

- Systolic Blood Pressure
- Diastolic Blood Pressure
- Mean Arterial Pressure (MAP)
- Pulse Pressure
- HDL Cholesterol
- LDL Cholesterol
- Cholesterol Ratio
- Symptom Count

### 5.4 Outlier Detection

- Applied the Interquartile Range (IQR) method.
- Identified extreme values in continuous variables.
- Retained clinically plausible extreme values.
- No records were removed.

### 5.5 Feature Scaling

StandardScaler was integrated into machine learning pipelines to standardize numerical features.

This is particularly important for distance-based algorithms such as KNN and SVM.

### 5.6 Feature Selection

- Removed Patient ID.
- Removed Patient Name.
- Retained 15 engineered and encoded features.
- Prepared the final dataset for model training.

## 6. Exploratory Data Analysis (EDA)

Exploratory Data Analysis was performed to understand the dataset and identify patterns.

The following analyses were conducted:

- Target distribution analysis.
- Numerical feature distribution analysis.
- Categorical feature analysis.
- Correlation matrix analysis.
- Feature relationship analysis.
- Feature importance analysis.

### Key EDA Findings

1. The dataset contains an almost equal number of stroke and non-stroke records.
2. Clinical measurements show substantial overlap between the two diagnosis groups.
3. Individual features show weak correlations with the target.
4. Engineered features did not substantially improve class separation.
5. No strong predictive feature was identified.

## 7. Machine Learning Models

Six different classification algorithms were implemented and evaluated.

### Models Used

**1. Logistic Regression**

A supervised classification algorithm used as a baseline model. It estimates the probability of a binary outcome.

**2. Decision Tree**

A tree-based algorithm that uses decision rules to classify observations.

**3. Random Forest**

An ensemble learning algorithm that combines multiple decision trees to improve prediction stability.

**4. Support Vector Machine (SVM)**

A classification algorithm that identifies decision boundaries between different classes. An RBF kernel was used.

**5. K-Nearest Neighbors (KNN)**

A distance-based classification algorithm that predicts a class based on the nearest observations.

**6. Gradient Boosting**

An ensemble learning algorithm that builds multiple decision trees sequentially to improve predictions.

## 8. Model Training and Hyperparameter Tuning

All six models were trained and evaluated using a common experimental setup.

### Training Configuration

- Training/Test Split: 80/20
- Training Records: 12,000
- Testing Records: 3,000
- Random State: 42
- Cross-validation: 5-Fold Stratified Cross-Validation
- Hyperparameter Optimization: GridSearchCV
- Primary Tuning Metric: ROC-AUC

A total of 96 model configurations were trained and compared.

The same stratified train/test split was used for all six models to ensure a fair comparison.

## 9. Model Evaluation and Comparison

Five evaluation metrics were used:

- Accuracy
- Precision
- Recall
- F1-Score
- ROC-AUC

### Test Results

| Model | Accuracy | Precision | Recall | F1-Score | ROC-AUC |
|---|---:|---:|---:|---:|---:|
| Gradient Boosting | 0.509 | 0.508 | 0.492 | 0.500 | 0.505 |
| SVM | 0.490 | 0.488 | 0.477 | 0.482 | 0.503 |
| Random Forest | 0.508 | 0.506 | 0.507 | 0.506 | 0.503 |
| Logistic Regression | 0.496 | 0.493 | 0.446 | 0.468 | 0.497 |
| KNN | 0.488 | 0.486 | 0.477 | 0.481 | 0.494 |
| Decision Tree | 0.488 | 0.486 | 0.516 | 0.501 | 0.486 |

### Result Interpretation

Gradient Boosting achieved the highest test ROC-AUC of approximately 0.505.

However, all six models demonstrated performance close to random guessing.

This indicates that the models did not learn meaningful predictive relationships from the supplied dataset.

The results highlight the importance of dataset quality and meaningful feature-target relationships in machine learning.

**The highest score must not be interpreted as evidence of a reliable stroke prediction model.**

## 10. Limitations and Future Improvements

### Project Limitations

- Weak predictive relationships in the supplied dataset.
- Uncertainty regarding the dataset generation process.
- Limited predictive power across all six algorithms.
- Feature engineering and categorical encoding were performed before the train/test split, creating a potential source of optimistic evaluation bias.
- No independent external clinical validation was performed.

### Future Improvements

1. Investigate alternative datasets with documented real-world provenance.
2. Explore additional relevant clinical features.
3. Investigate the original dataset generation process.
4. Improve preprocessing and feature engineering methodology.
5. Apply additional validation techniques.
6. Evaluate model performance on independent datasets.
7. Conduct further fairness and bias assessments.

## 11. Ethical Considerations

Medical machine learning applications require careful consideration of patient safety, privacy, and fairness.

This project considered:

- Gender and age-related fairness.
- False-positive and false-negative predictions.
- Data privacy and provenance.
- Model transparency and explainability.
- Human supervision in medical decision-making.

Due to the near-chance evaluation results, the developed models are not suitable for clinical deployment.

## 12. Project Structure

```text
stroke-prediction-ml-project/
│
├── README.md
│
├── Stroke_Risk_Separate_6_Models_Select_Best.ipynb
│
├── train_export.py
│
├── backend_api.py
│
├── index.html
│
├── app.js
│
├── styles.css
│
├── requirements.txt
│
├── start_app.bat
│
├── six_model_comparison.csv
│
└── stroke_prediction_dataset.csv
```

### File Descriptions

| File | Description |
|---|---|
| README.md | Project documentation |
| Jupyter Notebook | Model training and comparison |
| train_export.py | Training and model export script |
| backend_api.py | Flask backend API |
| index.html | Web application interface |
| app.js | Frontend JavaScript |
| styles.css | Frontend styling |
| requirements.txt | Python dependencies |
| start_app.bat | Windows application launcher |
| six_model_comparison.csv | Model evaluation results |
| stroke_prediction_dataset.csv | Original project dataset |

## 13. Installation and Setup

### Requirements

- Python 3.x
- Jupyter Notebook
- Visual Studio Code (optional)
- Required Python libraries

### Step 1: Clone the Repository

```bash
git clone https://github.com/nishani-dematagoda/stroke-prediction-ml-project.git
```

### Step 2: Navigate to the Project Directory

```bash
cd stroke-prediction-ml-project
```

### Step 3: Create a Virtual Environment

```bash
python -m venv .venv
```

### Step 4: Activate the Environment

Windows:

```bash
.venv\Scripts\activate
```

macOS/Linux:

```bash
source .venv/bin/activate
```

### Step 5: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 6: Open the Jupyter Notebook

```bash
jupyter notebook
```

Open:

`Stroke_Risk_Separate_6_Models_Select_Best.ipynb`

Run the notebook cells to perform the preprocessing, training, tuning, and evaluation workflow.

## 14. Running the Web Application

After generating the model artifact at `results/best_stroke_model.pkl`:

**Step 1:** Start the Flask backend.

```bash
python backend_api.py
```

**Step 2:** Open another terminal and start the frontend server.

```bash
python -m http.server 5501
```

**Step 3:** Open the application in your browser.

```text
http://127.0.0.1:5501
```

Windows users can also use:

```text
start_app.bat
```

**Application Security Note:** The prototype uses browser localStorage for demonstration account, profile, and history information. It does not implement secure production authentication. Do not enter real personal or medical information.

## 15. Team Members and Contributions

This project was completed collaboratively by six undergraduate students.

| Team Member | Preprocessing Contribution | ML Model |
|---|---|---|
| Iduwara L.W.A.P. | Feature Engineering | Random Forest |
| Aashik M.R.M. | Outlier Detection & Treatment | KNN |
| Malshan M.K.T. | Feature Scaling & Normalization | Gradient Boosting |
| Dematagoda D.D.N.L. | Data Cleaning & Missing Value Handling | Logistic Regression |
| Jayalath W.M.N. | Feature Selection | Support Vector Machine |
| Ranathunga R.A.T.B. | Categorical Encoding | Decision Tree |

Each member contributed to a specific preprocessing stage and developed an individual machine learning model as part of the collaborative project.

## 16. AI Tool Usage Declaration

Generative AI tools, including ChatGPT and Claude, were used as supporting tools during the development process.

AI assistance included:

- Understanding machine learning concepts.
- Debugging Python and scikit-learn code.
- Suggesting preprocessing improvements.
- Understanding model evaluation metrics.
- Supporting project report structure and formatting.

All AI-generated suggestions were reviewed by the team. The team retained responsibility for the implementation, verification, analysis, and final project outcomes.

## 17. References

1. Incribo Inc. (2023). *Stroke Prediction Dataset*. Kaggle. https://www.kaggle.com/datasets/teamincribo/stroke-prediction

2. Pedregosa, F., et al. (2011). Scikit-learn: Machine Learning in Python. *Journal of Machine Learning Research*, 12, 2825–2830.

3. McKinney, W. (2010). Data Structures for Statistical Computing in Python.

4. Harris, C. R., et al. (2020). Array Programming with NumPy. *Nature*, 585, 357–362.

5. Hunter, J. D. (2007). Matplotlib: A 2D Graphics Environment. *Computing in Science & Engineering*, 9(3), 90–95.

6. Breiman, L. (2001). Random Forests. *Machine Learning*, 45, 5–32.

7. Cortes, C., & Vapnik, V. (1995). Support-Vector Networks. *Machine Learning*, 20, 273–297.

8. Fawcett, T. (2006). An Introduction to ROC Analysis. *Pattern Recognition Letters*, 27(8), 861–874.

## 18. Conclusion

This project successfully implemented a complete machine learning workflow for stroke prediction, covering data preprocessing, feature engineering, exploratory data analysis, model development, hyperparameter tuning, and performance evaluation.

Six classification algorithms were trained and compared using a common evaluation methodology.

Although the models achieved near-chance predictive performance, the project provided valuable practical experience in machine learning development, collaborative programming, data preprocessing, model evaluation, and ethical considerations.

The most important lesson from this project is that **high-quality data is essential for developing meaningful machine learning models.**

---

**Developed as an academic group project at Sri Lanka Institute of Information Technology (SLIIT).**

**Module:** IT2011 – Artificial Intelligence and Machine Learning

**Group:** 2026-Y2-S1-MLB-B8G2-08
