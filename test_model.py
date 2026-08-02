import pickle
from Utils.preprocessing import transform_text

with open("Models/naive_bayes_model.pkl", "rb") as file:
    model = pickle.load(file)

with open("Models/count_vectorizer.pkl", "rb") as file:
    cv = pickle.load(file)

message = input("Enter an email: ")

processed = transform_text(message)

vector = cv.transform([processed])

prediction = model.predict(vector)

if prediction[0] == 1:
    print("Spam")
else:
    print("Ham (Not Spam)")