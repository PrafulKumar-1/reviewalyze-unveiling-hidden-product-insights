import pandas as pd
import nltk
from nltk.sentiment.vader import SentimentIntensityAnalyzer
from sklearn.model_selection import train_test_split
from sklearn.naive_bayes import MultinomialNB
from sklearn.metrics import accuracy_score, classification_report
from sklearn.feature_extraction.text import TfidfVectorizer

# Download required NLTK data (only needs to be done once)
nltk.download('vader_lexicon', quiet=True)
nltk.download('stopwords', quiet=True)

# Sample product review data (replace with your actual data)
data = {
    'review': [
        "This product is amazing! I love it so much.",
        "It's okay, nothing special. I expected more.",
        "Absolutely terrible! Waste of money. Do not buy!",
        "Pretty good, does the job. I'm satisfied.",
        "The worst product I have ever purchased. Complete garbage.",
        "It's alright, could be better. I'm neutral about it.",
        "Fantastic! Exceeded my expectations. Highly recommended.",
        "Not bad, but not great either. Just average.",
        "Extremely disappointed. The product broke after only one use.",
        "I'm very happy with this purchase. Great value for the price."
    ],
    'sentiment': [
        "Raving",
        "Meh",
        "Rant",
        "Raving",
        "Rant",
        "Meh",
        "Raving",
        "Meh",
        "Rant",
        "Raving"
    ]
}

df = pd.DataFrame(data)

# Sentiment Analysis using VADER
sid = SentimentIntensityAnalyzer()

def analyze_sentiment(review):
    scores = sid.polarity_scores(review)
    compound_score = scores['compound']
    if compound_score >= 0.5:
        return "Raving"
    elif compound_score <= -0.5:
        return "Rant"
    else:
        return "Meh"

df['predicted_sentiment_vader'] = df['review'].apply(analyze_sentiment)

# Feature Extraction using TF-IDF
tfidf_vectorizer = TfidfVectorizer(stop_words='english')
X = tfidf_vectorizer.fit_transform(df['review'])
y = df['sentiment']

# Split data into training and testing sets
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# Train a Multinomial Naive Bayes classifier
model = MultinomialNB()
model.fit(X_train, y_train)

# Make predictions on the test set
y_pred = model.predict(X_test)

# Evaluate the model
accuracy = accuracy_score(y_test, y_pred)
print(f"Accuracy: {accuracy}")

print(classification_report(y_test, y_pred))

# Compare VADER predictions with actual sentiment
print("\nComparison of VADER predictions with actual sentiment:")
print(df[['review', 'sentiment', 'predicted_sentiment_vader']])