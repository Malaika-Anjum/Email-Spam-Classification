# Email Spam Classification

## Overview

This project implements an Email Spam Classification system using Machine Learning. It automatically classifies an email or SMS message as **Spam** or **Ham (Not Spam)** using a labelled dataset.

The project covers the full machine learning workflow: exploratory data analysis, text preprocessing, feature extraction, model training, evaluation, and prediction on new messages.

---

## Dataset

- **Dataset:** Spam Email/SMS Dataset
- **Total Records:** 5,572
- **Features:**
  - **Category** – Target label (`spam` or `ham`)
  - **Message** – Email/SMS text

The original dataset is available in `Dataset/spam.csv`; the cleaned version is stored in `Dataset/processed_spam.csv`.

---

## Project Workflow

1. Load and explore the dataset
2. Clean and preprocess text messages
3. Encode target labels
4. Extract text features using Bag of Words (`CountVectorizer`)
5. Split the data into training and testing sets
6. Train a Multinomial Naive Bayes classifier
7. Evaluate the model using classification metrics and a confusion matrix
8. Save the trained model and vectorizer
9. Classify new email or SMS messages

---

## Text Preprocessing

The following preprocessing techniques are applied:

- Convert text to lowercase
- Tokenize text
- Remove non-alphanumeric tokens
- Remove English stopwords
- Apply Porter stemming

The reusable preprocessing function is available in `Utils/preprocessing.py`.

---

## Machine Learning Algorithm

**Model Used**

- Multinomial Naive Bayes

**Reason**

Multinomial Naive Bayes is a fast and effective algorithm for text classification, particularly when messages are represented using Bag of Words features.

---

## Feature Extraction

Cleaned messages are converted to numerical vectors using:

- CountVectorizer (Bag of Words)

This representation enables the classifier to process text as numerical input.

---

## Evaluation Metrics

The saved model was evaluated using:

- Accuracy: **97.09%**
- Precision: **83.97%**
- Recall: **96.32%**
- F1 Score: **89.73%**
- Confusion Matrix

The detailed metrics and visualizations are saved in `Results/`.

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
|
|-- Dataset/
|   |-- spam.csv
|   `-- processed_spam.csv
|
|-- Notebook/
|   |-- 01_EDA_and_Preprocessing.ipynb
|   |-- 02_Naive_Bayes.ipynb
|   `-- Email_Spam_Classification.ipynb
|
|-- Models/
|   |-- count_vectorizer.pkl
|   `-- naive_bayes_model.pkl
|
|-- Results/
|   |-- evaluation_metrics.txt
|   `-- confusion-matrix and evaluation plots
|
|-- Images/
|   `-- exploratory data analysis charts
|
|-- Utils/
|   |-- __init__.py
|   `-- preprocessing.py
|
|-- test_model.py
|-- requirements.txt
|-- README.md
`-- .gitignore
```

---

## Installation

Create and activate a virtual environment:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

Install the required packages:

```powershell
pip install -r requirements.txt
```

Download the required NLTK resources once:

```powershell
python -c "import nltk; nltk.download('punkt_tab'); nltk.download('stopwords')"
```

---

## Run a Prediction

From the project root, run:

```powershell
python test_model.py
```

Enter an email or SMS message when prompted. The script loads the saved artifacts from `Models/` and prints either `Spam` or `Ham (Not Spam)`.

---

## Future Improvements

- Compare multiple machine learning algorithms
- Use TF-IDF feature extraction
- Perform hyperparameter tuning
- Build a web application using Flask or Streamlit
- Deploy the model for real-time spam detection

---

## Learning Outcomes

This project demonstrates understanding of:

- Data preprocessing
- Natural Language Processing (NLP)
- Feature extraction
- Machine learning model training
- Model evaluation
- Text classification using Python

---

## Author

**Malaika Anjum**
Software Engineering Student | Aspiring AI & Machine Learning Engineer
