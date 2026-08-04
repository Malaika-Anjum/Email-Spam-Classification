# Email Spam Classification

## Overview

This project implements an Email Spam Classification system using Machine Learning. It automatically classifies an email or SMS message as **Spam** or **Ham (Not Spam)** using a labeled dataset from Kaggle.

The project demonstrates a complete Natural Language Processing (NLP) workflow, including exploratory data analysis, text preprocessing, feature extraction, model training, evaluation, and prediction on unseen messages.

---

## Dataset

- **Source:** Kaggle
- **Dataset:** Spam Email/SMS Dataset
- **Total Records:** 5,572
- **Features:**
  - **Category** – Target label (`spam` or `ham`)
  - **Message** – Email/SMS text

The original dataset is stored in:

```text
Dataset/spam.csv
```

The processed dataset is generated during preprocessing and saved as:

```text
Dataset/processed_spam.csv
```

---

## Project Workflow

1. Load the dataset
2. Perform Exploratory Data Analysis (EDA)
3. Clean and preprocess text messages
4. Encode target labels
5. Extract text features using Bag of Words (`CountVectorizer`)
6. Split the dataset into training and testing sets
7. Train a Multinomial Naive Bayes classifier
8. Evaluate model performance
9. Save the trained model and CountVectorizer
10. Predict new email or SMS messages

---

## Text Preprocessing

The preprocessing pipeline includes:

- Convert text to lowercase
- Tokenize text
- Remove non-alphanumeric tokens
- Remove English stopwords
- Apply Porter Stemming

These preprocessing steps prepare the text for feature extraction and improve the overall performance of the machine learning model.

---

## Feature Extraction

The cleaned text is transformed into numerical features using:

- **CountVectorizer (Bag of Words)**

This converts every message into a numerical vector that can be processed by machine learning algorithms.

---

## Machine Learning Algorithm

### Model

- Multinomial Naive Bayes

### Why Naive Bayes?

Multinomial Naive Bayes is widely used for text classification because it is:

- Fast
- Memory efficient
- Simple to implement
- Highly effective for Bag of Words representations

---

## Model Evaluation

The model is evaluated using the following metrics:

- Accuracy
- Precision
- Recall
- F1 Score
- Confusion Matrix

Evaluation outputs and visualizations are available in the **Results** directory.

---

## Technologies Used

- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- NLTK
- Scikit-learn
- Jupyter Notebook

---

## Project Structure

```text
Email-Spam-Classification/
│
├── Dataset/
│   ├── spam.csv
│   └── processed_spam.csv
│
├── Notebook/
│   ├── 01_EDA_and_Preprocessing.ipynb
│   ├── 02_Naive_Bayes.ipynb
│   ├── 03_Logistic_Regression.ipynb
│   ├── 04_SVM.ipynb
│   └── 05_Model_Comparison.ipynb
│
├── Models/
│   ├── naive_bayes_model.pkl
|   ├── logistic_regression_model.pkl
│   └── count_vectorizer.pkl
│
├── Results/
│   ├── confusion_matrix.png
│   ├── evaluation_metrics.txt
│   └── visualizations

├── naive_bayes_confusion_matrix.png
├── naive_bayes_metrics.txt
├── logistic_regression_confusion_matrix.png
└── logistic_regression_metrics.txt

│
├── requirements.txt
├── README.md
└── .gitignore
```

---

## Installation

Clone the repository:

```bash
git clone https://github.com/<your-username>/Email-Spam-Classification.git
```

Move into the project directory:

```bash
cd Email-Spam-Classification
```

Install the required packages:

```bash
pip install -r requirements.txt
```

Download the required NLTK resources:

```python
import nltk

nltk.download("punkt")
nltk.download("stopwords")
```

---

## Running the Project

1. Open Jupyter Notebook.

2. Execute the notebooks in the following order:

```
01_EDA_and_Preprocessing.ipynb
↓
02_Naive_Bayes.ipynb
↓
03_Logistic_Regression.ipynb
↓
04_SVM.ipynb
↓
05_Model_Comparison.ipynb
```

---

## Results

The project includes:

- Exploratory Data Analysis
- Text preprocessing pipeline
- Bag of Words feature extraction
- Machine learning model training
- Performance evaluation
- Prediction on unseen messages

Performance metrics and generated visualizations are stored in the **Results** folder.

---

## Future Improvements

- Compare additional machine learning algorithms
- Use TF-IDF feature extraction
- Perform hyperparameter tuning
- Build a web application using Flask or Streamlit
- Deploy the model for real-time spam detection

---

## Learning Outcomes

This project demonstrates practical understanding of:

- Exploratory Data Analysis (EDA)
- Data Cleaning
- Natural Language Processing (NLP)
- Text Preprocessing
- Feature Engineering
- Machine Learning Model Training
- Model Evaluation
- Text Classification using Python

---

## Author

**Malaika Anjum**
