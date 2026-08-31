# Healthcare Risk Stratification Model

A machine learning based system that classifies patients into risk categories using their health data, with an interactive dashboard for visualization.

## 🎯 Project Overview

This project analyzes patient health data (diagnoses, lab results, treatment outcomes) and predicts a **risk category** for each patient using a trained classification model. The results are displayed through an interactive **Streamlit dashboard**, allowing easy exploration of patient risk levels.

## 🛠️ Tech Stack

- **Python** – Core programming language
- **Pandas** – Data cleaning and manipulation
- **Scikit-learn** – Model training and evaluation
- **Streamlit** – Interactive web dashboard
- **SQL (MySQL)** – Patient database management (Patients, Diagnoses, Labs, Outcomes tables)

## 📁 Project Structure

```
Healthcare-Risk-Model/
│
├── Data/                  # Raw and processed datasets (CSV files)
├── Notebooks/             # Jupyter notebooks for EDA and model training
├── Models/                # Saved trained model (Risk_model1.pkl)
├── App/                   # Streamlit application (Risk_Model.py)
├── .gitignore
└── README.md
```

## 🚀 How to Run

1. Clone this repository
   ```
   git clone <your-repo-url>
   ```
2. Install dependencies
   ```
   pip install pandas scikit-learn streamlit
   ```
3. Navigate to the App folder and run the Streamlit app
   ```
   cd App
   streamlit run Risk_Model.py
   ```

## 📊 Model Details

- **Algorithm**: Logistic Regression (from scikit-learn, `max_iter=500`)
- **Input Features**: `Age`, `LengthofStay`, `TreatementCost`, `AbnormalLabCount`
- **Target Variable**: `OutcomeEncoded` (encoded patient outcome)
- **Output**: Risk category classification (e.g. Low / Medium / High risk)

## ⚠️ Model Performance & Honest Limitations

The current model achieves approximately **50% accuracy**, tested on a small synthetic dataset (~30 samples). This is primarily due to:

- Limited dataset size (synthetic data, not real-world scale)
- Class imbalance in the sample data

**Why I'm sharing this honestly:** Rather than overstating results, I believe it's more valuable to demonstrate an understanding of *why* a model underperforms and what would improve it. With a larger, real-world dataset, this pipeline (data cleaning → feature engineering → model training → evaluation) would scale to produce much more reliable predictions.

### Future Improvements
- Collect/use a larger real-world healthcare dataset
- Try ensemble models (Random Forest, XGBoost) for better accuracy
- Add cross-validation for more robust evaluation
- Feature engineering on lab results and diagnosis codes

## 📌 Database Schema (MySQL)

The project uses a relational database with the following tables:
- **Patients** – Patient demographic information
- **Diagnoses** – Diagnosis records linked to patients
- **Labs** – Lab test results
- **Outcomes** – Treatment outcomes and costs

## 👤 Author

**Gyanesh Patel**
MCA Student | Aspiring Software Developer
[GitHub Profile](https://github.com/gyaneshpatel1180-ai)
