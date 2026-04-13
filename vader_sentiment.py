from nltk.sentiment import SentimentIntensityAnalyzer

# Initialize analyzer
sia = SentimentIntensityAnalyzer()

def analyze(text):
    score = sia.polarity_scores(text)
    
    if score['compound'] > 0:
        return "Positive 😊"
    elif score['compound'] < 0:
        return "Negative 😠"
    else:
        return "Neutral 😐"

# Test sentences
texts = [
    "I love this phone!",
    "This is the worst service ever.",
    "It is okay, not great."
]

for t in texts:
    print("Text:", t)
    print("Sentiment:", analyze(t))
    print()