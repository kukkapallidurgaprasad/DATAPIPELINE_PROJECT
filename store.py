import pandas as pd

def save_output(features, vectors):
    df = pd.DataFrame(vectors.toarray(), columns=features)
    df.to_csv("data/processed_output.csv", index=False)
