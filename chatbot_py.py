
# -*- coding: utf-8 -*-

import nltk
import random
import numpy as np
import json
import pickle

from nltk.stem import WordNetLemmatizer
from tensorflow.keras.models import load_model

lemmatizer = WordNetLemmatizer()

# Load chatbot data
with open('intents.json', 'r', encoding='utf-8') as json_file:
    intents = json.load(json_file)

with open('words.pkl', 'rb') as f:
    words = pickle.load(f)

with open('classes.pkl', 'rb') as f:
    classes = pickle.load(f)

model = load_model('chatbotmodel.h5')


def clean_up_sentence(sentence):
    sentence_words = nltk.word_tokenize(sentence)
    sentence_words = [
        lemmatizer.lemmatize(word.lower())
        for word in sentence_words
    ]
    return sentence_words


def bag_of_words(sentence):
    sentence_words = clean_up_sentence(sentence)
    bag = [0] * len(words)

    for w in sentence_words:
        for i, word in enumerate(words):
            if word == w:
                bag[i] = 1

    return np.array(bag)


def predict_class(sentence):
    bow = bag_of_words(sentence)
    res = model.predict(np.array([bow]), verbose=0)[0]

    ERROR_THRESHOLD = 0.25

    results = [
        [i, r] for i, r in enumerate(res)
        if r > ERROR_THRESHOLD
    ]

    results.sort(key=lambda x: x[1], reverse=True)

    return_list = []

    for r in results:
        return_list.append({
            'intent': classes[r[0]],
            'probability': str(r[1])
        })

    return return_list


def get_response(intents_list, intents_json):

    if not intents_list:
        return "Sorry, I didn't understand that. Please try again."

    tag = intents_list[0]['intent']

    for i in intents_json['intents']:
        if i['tag'] == tag:
            return random.choice(i['responses'])

    return "Sorry, I don't have an answer for that."


# Function used by the Tkinter GUI
def chat(message):
    ints = predict_class(message)
    return get_response(ints, intents)


# Run in terminal only when this file is executed directly
if __name__ == "__main__":
    print("GO! BOT IS RUNNING")

    while True:
        message = input("You: ")

        if message.lower() in ["exit", "quit", "bye"]:
            print("Bot: Goodbye!")
            break

        print("Bot:", chat(message))
