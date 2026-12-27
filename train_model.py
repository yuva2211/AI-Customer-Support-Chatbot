
import json
import pickle

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import Pipeline

# Load dataset
with open("dataset/intents.json", "r", encoding="utf-8") as file:
    data = json.load(file)

questions = []
labels = []

# Prepare training data
for intent in data["intents"]:
    for pattern in intent["patterns"]:
        questions.append(pattern)
        labels.append(intent["tag"])

# Create NLP model
model = Pipeline([
    ("tfidf", TfidfVectorizer(ngram_range=(1, 2))),
    ("classifier", LogisticRegression(max_iter=1000))
])

# Train model
model.fit(questions, labels)

# Save trained model
with open("model/chatbot_model.pkl", "wb") as file:
    pickle.dump(model, file)

print("Chatbot NLP model trained successfully!")
print("Total training questions:", len(questions))
print("Total intents:", len(set(labels)))
