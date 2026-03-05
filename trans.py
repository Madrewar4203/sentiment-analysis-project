import spacy

# Load the pre-trained model
nlp = spacy.load("en_core_web_sm")

# Sample comments (replace with your own dataset)
comments = [
    "I love this product! It's amazing.",
    "This is a neutral statement.",
    "I really dislike the service provided."
]

# Analyze sentiment for each comment
for comment in comments:
    doc = nlp(comment)
    sentiment_score = doc.sentiment
    print(f"Comment: {comment}")
    print(f"Sentiment Score: {sentiment_score}")
    print()
 