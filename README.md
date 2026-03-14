# 🍷 Wine Quality Prediction using Machine Learning

## 📌 Project Overview

Wine Quality Prediction is a machine learning project that predicts the quality of wine based on its physicochemical properties. The goal of this project is to build a classification model that can determine whether a wine is of good quality or poor quality using various chemical features.

This project demonstrates the complete **Machine Learning pipeline**, including data preprocessing, exploratory data analysis, model training, evaluation, and prediction.

---

## 📂 Dataset Description

The dataset contains several chemical properties of wine samples. These properties influence the quality of the wine.

### Features in the Dataset

| Feature              | Description                                          |
| -------------------- | ---------------------------------------------------- |
| Fixed Acidity        | Amount of non-volatile acids in wine                 |
| Volatile Acidity     | Amount of acetic acid in wine                        |
| Citric Acid          | Helps add freshness and flavor                       |
| Residual Sugar       | Amount of sugar remaining after fermentation         |
| Chlorides            | Amount of salt in wine                               |
| Free Sulfur Dioxide  | Prevents microbial growth                            |
| Total Sulfur Dioxide | Total SO₂ content                                    |
| Density              | Density of the wine                                  |
| pH                   | Acidity or basicity level                            |
| Sulphates            | Wine additive contributing to antimicrobial activity |
| Alcohol              | Alcohol percentage in wine                           |
| Quality              | Target variable indicating wine quality score        |

---

## ⚙️ Technologies Used

* Python
* NumPy
* Pandas
* Scikit-learn
* Matplotlib
* Seaborn
* Jupyter Notebook / VS Code

---

## 🧠 Machine Learning Workflow

### 1️⃣ Data Collection

The wine dataset is loaded using **Pandas** and analyzed to understand its structure and features.

### 2️⃣ Data Preprocessing

* Checking missing values
* Data cleaning
* Feature selection
* Converting quality into classification labels (Good / Bad)

Example:

* Quality ≥ 5 → Good Wine
* Quality < 5 → Bad Wine

### 3️⃣ Exploratory Data Analysis (EDA)

Visualization techniques are used to understand relationships between features and wine quality.

Examples:

* Correlation heatmap
* Distribution plots
* Feature importance analysis

### 4️⃣ Model Training

A classification model is trained using **Scikit-learn** to learn patterns in the dataset.

Common algorithms used:

* Logistic Regression
* Random Forest Classifier
* Support Vector Machine (SVM)

### 5️⃣ Model Evaluation

The model performance is evaluated using metrics such as:

* Accuracy Score
* Confusion Matrix
* Precision
* Recall
* F1 Score

### 6️⃣ Prediction System

The trained model can predict whether a wine sample is **good quality or bad quality** based on input features.

Example input:

```
Fixed Acidity: 7.4
Volatile Acidity: 0.70
Citric Acid: 0.00
Residual Sugar: 1.9
Chlorides: 0.076
Free Sulfur Dioxide: 11
Total Sulfur Dioxide: 34
Density: 0.9978
pH: 3.51
Sulphates: 0.56
Alcohol: 9.4
```

Output:

```
Predicted Wine Quality: Good Wine
```

---

## 📊 Project Structure

```
Wine-Quality-Prediction
│
├── winequality.csv
├── wine_quality_prediction.ipynb
├── model_training.py
├── prediction_system.py
└── README.md
```

---

## ▶️ How to Run the Project

### 1️⃣ Clone the Repository

```
git clone https://github.com/your-username/wine-quality-prediction.git
```

### 2️⃣ Install Required Libraries

```
pip install numpy pandas scikit-learn matplotlib seaborn
```

### 3️⃣ Run the Notebook or Script

```
python model_training.py
```

---

## 📈 Future Improvements

* Use advanced models like **XGBoost or Gradient Boosting**
* Deploy the model using **Flask or Streamlit**
* Build a web interface for real-time wine quality prediction
* Use larger datasets for better accuracy

---

## 🎯 Learning Outcomes

This project helps in understanding:

* Data preprocessing and cleaning
* Exploratory data analysis
* Classification algorithms
* Model evaluation techniques
* Building a machine learning prediction system

---

## 👩‍💻 Author

**Manshi Bachhan**
Computer Science Engineering Student
Interested in **Machine Learning, Data Science, and Software Development**
