# Email Spam Classification

This project classifies an email or SMS message as spam or ham using a `CountVectorizer` and a Multinomial Naive Bayes model.

## Setup

Create and activate a virtual environment, then install the dependencies:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

Download the NLTK resources once:

```powershell
python -c "import nltk; nltk.download('punkt_tab'); nltk.download('stopwords')"
```

## Run a prediction

Run this command from the project root:

```powershell
python test_model.py
```

Enter an email or SMS message when prompted. The script loads the artifacts in `Models/` and prints `Spam` or `Ham (Not Spam)`.

## Project layout

- `Dataset/`: original and processed data
- `Notebook/`: preprocessing and model-training notebooks
- `Models/`: saved vectorizer and Naive Bayes model
- `Utils/`: shared text preprocessing code
- `Results/` and `Images/`: evaluation outputs and exploratory charts
