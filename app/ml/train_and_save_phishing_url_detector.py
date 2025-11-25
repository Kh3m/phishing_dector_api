from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
import pandas as pd
import joblib
from app.libs.paths import DATASET_PATH, MODEL_PATH, VECTORIZER_PATH

# Load data
df = pd.read_csv(DATASET_PATH)

# Remove rows with missing status
df = df.dropna(subset=["status"])

# Encode labels
y = df["status"].map({"legitimate": 0, "phishing": 1})

# Remove unmapped or NaN rows
valid_index = y.dropna().index
y = y.loc[valid_index]
X = df.loc[valid_index, "url"]

# Vectorize URLs
vectorizer = TfidfVectorizer(analyzer='char_wb', ngram_range=(3,5))
X_vec = vectorizer.fit_transform(X)

# Train/test split
X_train, X_test, y_train, y_test = train_test_split(X_vec, y, test_size=0.2, random_state=42)

# Train model
model = LogisticRegression(max_iter=2000)
model.fit(X_train, y_train)

print("Accuracy:", model.score(X_test, y_test))

# Save model + vectorizer
joblib.dump(model, MODEL_PATH)
joblib.dump(vectorizer, VECTORIZER_PATH)

print("Model saved to:", MODEL_PATH)
print("Vectorizer saved to:", VECTORIZER_PATH)