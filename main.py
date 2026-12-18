"""
Next Word Prediction for Multiple Sentences
Small Project - Using N-Gram (Markov Chain) Model
No heavy libraries needed. Works with pure Python.
"""
from collections import defaultdict, Counter
import re, random

# 1. Training data - multiple sentences
sentences = [
    "i love machine learning",
    "i love deep learning",
    "i love artificial intelligence",
    "machine learning is very interesting",
    "deep learning is a part of machine learning",
    "artificial intelligence is the future",
    "i am a btech student",
    "i am studying computer science",
    "computer science is my favourite subject",
    "we are learning python programming",
    "python programming is easy to learn",
    "data science uses machine learning",
    "the cat is sitting on the mat",
    "the dog is running in the park",
    "i want to become a data scientist",
    "i want to learn new technologies",
    "today we have a class",
    "today we completed the project",
    "the project is based on next word prediction",
    "next word prediction is used in keyboards",
]

# 2. Build model: word -> list of next words
model = defaultdict(Counter)

for sentence in sentences:
    words = re.findall(r"[a-z']+", sentence.lower())
    for i in range(len(words) - 1):
        current_word = words[i]
        next_word = words[i + 1]
        model[current_word][next_word] += 1

# Also build bigram model: (word1, word2) -> next word for better accuracy
bigram_model = defaultdict(Counter)
for sentence in sentences:
    words = re.findall(r"[a-z']+", sentence.lower())
    for i in range(len(words) - 2):
        key = (words[i], words[i+1])
        bigram_model[key][words[i+2]] += 1

def predict_next_word(text, top_k=3):
    """Predict next word(s) for a given sentence"""
    words = re.findall(r"[a-z']+", text.lower())
    if not words:
        return []
    # Try bigram first
    if len(words) >= 2:
        key = (words[-2], words[-1])
        if key in bigram_model:
            return bigram_model[key].most_common(top_k)
    # Fallback to single word model
    last_word = words[-1]
    if last_word in model:
        return model[last_word].most_common(top_k)
    return []

def generate_sentence(start_text, length=6):
    """Generate a full sentence word by word"""
    result = start_text.lower().split()
    for _ in range(length):
        predictions = predict_next_word(" ".join(result), top_k=1)
        if not predictions:
            break
        result.append(predictions[0][0])
    return " ".join(result)

if __name__ == "__main__":
    print("=== Next Word Prediction for Multiple Sentences ===\n")
    
    test_sentences = [
        "i love",
        "machine learning is",
        "i am",
        "python programming is",
        "i want to",
        "the cat is",
        "today we",
        "next word prediction is",
    ]
    
    for text in test_sentences:
        preds = predict_next_word(text)
        print(f"Input: '{text}'")
        if preds:
            print("  Predicted next words:", [f"{w} ({c})" for w, c in preds])
        else:
            print("  No prediction found")
        print(f"  Generated sentence: {generate_sentence(text)}\n")
    
    # Interactive mode
    print("--- Try your own sentence (type 'exit' to stop) ---")
    while True:
        user_input = input("Enter sentence: ")
        if user_input.lower() == "exit":
            break
        preds = predict_next_word(user_input)
        print("Predictions:", preds if preds else "No prediction. Try words from training data.")
        print("Generated:", generate_sentence(user_input))
