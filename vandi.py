import pandas as pd
from text_preprocess import preprocess
from nb_model import build_and_evaluate

# load data
df = pd.read_csv("dataset_sentimen.csv")

# pastikan kolom sesuai
df.columns = ["review_text", "sentiment"]

# preprocessing
df["clean_text"] = df["review_text"].astype(str).apply(preprocess)

# training & evaluasi
model, vectorizer = build_and_evaluate(
    df["clean_text"],
    df["sentiment"]
)

print("\nModel Naive Bayes versi Vandi berhasil dijalankan.")
