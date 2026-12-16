# Stroke Risk Prediction – AI/ML Group Project

Academic group project completed in Year 2, Semester 1 for IT2011 – Artificial Intelligence at the Sri Lanka Institute of Information Technology (SLIIT). The project explores stroke-risk classification using clinical, demographic and lifestyle features.

> **Academic prototype only.** This project is not a clinically validated medical device and must not be used to diagnose, screen, or make treatment decisions. The supplied evaluation results are preliminary and show performance close to chance; they should not be presented as evidence of reliable prediction.

## Project contents

- `Stroke_Risk_Separate_6_Models_Select_Best.ipynb` – notebook that trains and compares six classification models.
- `train_export.py` – local training/export script.
- `backend_api.py` – Flask API for the prototype application.
- `index.html`, `app.js`, `styles.css` – browser interface.
- `start_app.bat` – Windows launcher.
- `results/six_model_comparison.csv` – preliminary model comparison exported from the notebook run.
- `stroke_prediction_dataset.csv` – original dataset supplied for the academic project.

## Models explored

1. Logistic Regression
2. Decision Tree
3. Random Forest
4. Support Vector Machine (SVM)
5. K-Nearest Neighbors (KNN)
6. Gradient Boosting

## Dataset

The project owner has stated that the dataset was obtained online, that all records and identifiers are synthetic, and that permission to share the dataset publicly has been confirmed. The original CSV is included as supplied. Add the original dataset webpage, publisher/author, download date, and licence or redistribution terms here so readers can verify and cite the source:

- **Dataset source:** [Add original URL]
- **Licence / redistribution terms:** [Add licence name or source permission details]

Do not replace the synthetic records with real patient information. If the source's redistribution terms do not permit redistribution, remove the CSV and provide the official source link and download instructions instead.

## Preliminary evaluation note

The included comparison CSV reports test ROC-AUC values close to 0.50 across the six models. This is close to chance-level discrimination. Treat these results as a learning outcome and investigate dataset quality, feature validity, leakage, and evaluation methodology before making any performance claim. A separate model summary and pickle from another training run were not included because their results do not match the notebook's comparison output; reconcile the runs before publishing a best-model claim or model artifact.

## Setup

Create and activate a virtual environment, then install dependencies:

```bash
python -m venv .venv
# Windows
.venv\Scripts\activate
# macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
```

Open the notebook in Jupyter from the repository root and run it. Alternatively, run `python train_export.py` to train and export a model artifact.

## Run the prototype application

After a model artifact has been generated at `results/best_stroke_model.pkl`:

1. Start the API with `python backend_api.py`.
2. In another terminal, run `python -m http.server 5501` from the repository root.
3. Open `http://127.0.0.1:5501` in your browser.

On Windows, `start_app.bat` can launch the backend and frontend.

**Prototype security note:** the current frontend stores account/profile/history information in browser `localStorage`. It is a demonstration-only implementation, not secure authentication or a production patient portal. Do not enter real personal or medical information. The current interface also contains legacy heart-risk/CardioGuard wording that should be corrected to stroke-risk terminology before a public demo.

## Team and individual contributions

This was completed as a collaborative university project. Add approved team member names and roles only with their agreement. The project report records Nishani Dematagoda's contribution as data cleaning and missing-value handling, and Logistic Regression model development. Distinguish this individual contribution from work completed by other team members.
