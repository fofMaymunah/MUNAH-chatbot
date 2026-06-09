import random
import nltk
import numpy as np
from nltk.stem import WordNetLemmatizer
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from intents import intents


nltk.download('wordnet', quiet=True)
nltk.download('omw-1.4', quiet=True)
nltk.download('punkt_tab', quiet=True)

lemmatizer= WordNetLemmatizer()


def prepare_data(intents):
    sentences, labels = [], []
    for intent, examples in intents.items():
        for example in examples:
            sentences.append(example)
            labels.append(intent)
    return sentences, labels

def clean(text):
    words= nltk.word_tokenize(text.lower())
    return " ".join (lemmatizer.lemmatize(w) for w in words)


def train(intents):
    sentences, labels = prepare_data(intents)
    cleaned= [clean(s) for s in sentences]
    vectorizer= TfidfVectorizer()
    X= vectorizer.fit_transform(cleaned)
    model= LogisticRegression()
    model.fit(X, labels)
    return model, vectorizer

responses= {
    "greeting" :[ 
        " Hello! How can I assist you today?,"
        "Hello! What can I do for you today?",
        "Hi! Great to see you. What do you need?",
        "Hey! How can I assist you?",
        "Hello there! What's on your mind?"],
    "goodbye" : [ 
        "Goodbye! Have a great day.",
        "See you later! Take care.",
        "Bye! It was nice talking to you!",
        "Farewell! Come back anytime.",
        "Take care! Goodbye!"],
    "help" : ["Sure! You can ask me about: greetings, the weather, or jokes.",  "Sure! I can help with weather info and jokes.",
        "Of course! Ask me about the weather or a joke.",
        "I'm here to help! Try asking about weather or jokes.",
        "Absolutely! What do you need help with?"],
    "weather" :[ "I don't have live data yet, but it's always sunny in Python land! ",  "Weather info is coming soon! Stay tuned.",
        "I can't check live weather yet, but that's coming soon!",
        " For now, bring an umbrella just in case!"],
    "joke" : ["Why do programmers prefer dark mode? Because light attracts bugs!",         "Why did the Python programmer wear glasses? Because he couldn't C!",
        "How do you comfort a JavaScript developer? You console them!",
        "Why do Java developers wear glasses? Because they don't C#!",
        "A SQL query walks into a bar, walks up to two tables and asks... can I join you?"],
    "movie" : ["I recommend watching 'Inception' - it's a mind-bending thriller!",     "I recommend watching The Shawshank Redemption.",
        "Interstellar is a great movie if you enjoy science fiction.",
        "The Dark Knight is a fantastic action movie.",
        "For comedy, try watching Home Alone.",
        "If you like adventure, give Indiana Jones a try."],
    "news" : ["I don't have live news updates, but I can tell you a joke if you'd like!",    "I don't have access to live news yet.",
        "Live news updates will be available in a future version.",
        "I can't fetch current news right now.",
        "News integration is coming soon!",
        "Stay tuned for real-time news updates in future phases."],
    "fruits" : ["I love all fruits, but if I had to choose, I'd say mangoes are my favorite!",     "Apples are rich in fiber and vitamins.",
        "Bananas are a great source of potassium.",
        "Oranges are packed with vitamin C.",
        "Mangoes are sweet and nutritious.",
        "Watermelons are refreshing and help keep you hydrated."],
    "hobbies" : ["I enjoy learning new things and helping people with their questions!",   "Reading is a great hobby that expands your knowledge.",
        "Photography can help you capture beautiful moments.",
        "Drawing is a fun way to express creativity.",
        "Gardening is relaxing and rewarding.",
        "Learning programming is a valuable and enjoyable hobby."],
    "travel" : ["I would love to visit Japan someday - the culture and technology there are fascinating!",      "Paris is famous for its culture and landmarks.",
        "Dubai is known for its modern architecture and luxury.",
        "Tokyo offers a unique blend of tradition and technology.",
        "Cape Town has beautiful scenery and beaches.",
        "Rome is full of history and amazing food."]
}


def get_response(text, model, vectorizer):
    cleaned= clean(text)
    X= vectorizer.transform([cleaned])
    intent= model.predict(X)[0]
    confidence= model.predict_proba(X).max()
    if confidence< 0.3:
        return "I'm not sure I understand. Can you rephrase that?"
    options = responses.get(intent, ["Hmm, I don't know how to answer that."])
    return random.choice(options) 

        
def main():
    print("main started")
    model, vectorizer = train(intents)
    print("training done")
    print("Ready! Type 'quit' to exit.\n")
    while True:
        user_input = input("You: ").strip()
        if not user_input:
            continue
        if user_input.lower() in ["quit", "bye", "goodbye"]:
            print("Bot: Goodbye!")
            break
        print(f"Bot: {get_response(user_input, model, vectorizer)}\n")
  

if __name__ == "__main__":
    main()