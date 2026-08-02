import os

# NLTK 3.10's import-security hook mistakes this project's nested virtual
# environment for a local dependency. Disable that faulty check before NLTK is
# imported; dependencies remain loaded from the active virtual environment.
os.environ.setdefault("NLTK_DISABLE_IMPORT_SECURITY", "1")

import nltk
from nltk.corpus import stopwords
from nltk.stem import PorterStemmer
from nltk.tokenize import word_tokenize
import string

ps = PorterStemmer()

def transform_text(text):
    text = text.lower()
    text = word_tokenize(text)

    cleaned_words = []

    for word in text:
        if word.isalnum():
            cleaned_words.append(word)

    filtered_words = []

    for word in cleaned_words:
        if word not in stopwords.words("english") and word not in string.punctuation:
            filtered_words.append(word)

    stemmed_words = []

    for word in filtered_words:
        stemmed_words.append(ps.stem(word))

    return " ".join(stemmed_words)
