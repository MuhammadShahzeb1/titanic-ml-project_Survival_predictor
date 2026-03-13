# 🚢 Titanic Survival Predictor

A machine learning web application that predicts whether a Titanic passenger would have survived, based on their details.

## 📊 Project Overview
- Performed Exploratory Data Analysis (EDA) on the Titanic dataset
- Cleaned and preprocessed data (missing values, encoding)
- Trained and compared Logistic Regression and Random Forest models
- Achieved **80% accuracy** with Logistic Regression
- Deployed as an interactive web app using Flask

## 🛠️ Tech Stack
- Python
- Pandas, NumPy
- Scikit-learn
- Matplotlib, Seaborn
- Flask

## 📁 Project Structure
```
titanic-ml-project/
├── data/                  # Dataset
├── titanic_app/           # Flask web app
│   ├── app.py             # Backend
│   ├── static/            # CSS
│   ├── templates/         # HTML
│   └── titanic_model.pkl  # Saved model
├── main.ipynb             # Analysis notebook
└── README.md
```

## 🚀 How to Run
1. Install dependencies:
```bash
   pip install pandas numpy scikit-learn flask
```
2. Navigate to app folder:
```bash
   cd titanic_app
```
3. Run the app:
```bash
   python app.py
```
4. Open browser at `http://127.0.0.1:5000`

## 📈 Model Performance
| Model | Accuracy |
|-------|----------|
| Logistic Regression | 80% |
| Random Forest | 79.3% |

## 👤 Author
Muhammad Shahzeb
