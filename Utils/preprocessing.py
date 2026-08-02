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