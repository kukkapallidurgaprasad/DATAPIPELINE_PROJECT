from sklearn.feature_extraction.text import TfidfVectorizer

def tokenize(text):
    return text.split()

def tfidf_vectorize(corpus):
    vectorizer = TfidfVectorizer()
    vectors = vectorizer.fit_transform(corpus)
    return vectors, vectorizer.get_feature_names_out()
