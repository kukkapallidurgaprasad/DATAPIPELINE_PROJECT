from pipeline.ingest import load_text
from pipeline.clean import clean_text
from pipeline.transform import tokenize, tfidf_vectorize
from pipeline.store import save_output

# 1. Ingest
raw_text = load_text("data/raw_test.txt")

# 2. Clean
cleaned_text = clean_text(raw_text)
print("cleaned_text")

# 3. Transform
tokens = tokenize(cleaned_text)
vectors, features = tfidf_vectorize([cleaned_text])

# 4. Store
save_output(features, vectors)

print("✅ Data pipeline executed successfully")
