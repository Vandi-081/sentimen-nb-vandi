from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.naive_bayes import MultinomialNB
from sklearn.model_selection import train_test_split
from sklearn.metrics import classification_report, confusion_matrix

def build_and_evaluate(texts, labels):
    vectorizer = TfidfVectorizer(ngram_range=(1,2))
    X = vectorizer.fit_transform(texts)

    X_train, X_test, y_train, y_test = train_test_split(
        X, labels, test_size=0.2, random_state=42, stratify=labels
    )

    model = MultinomialNB(alpha=1.0)
    model.fit(X_train, y_train)

    preds = model.predict(X_test)

    print("=== EVALUATION RESULT ===")
    print(classification_report(y_test, preds))
    print("=== CONFUSION MATRIX ===")
    print(confusion_matrix(y_test, preds))

    return model, vectorizer
