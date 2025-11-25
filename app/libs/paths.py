from pathlib import Path

# Paths
BASE_DIR = Path(__file__).parent

# Create 'saved' folder if it doesn't exist
(Path(BASE_DIR / "../ml/saved")).mkdir(exist_ok=True)

DATASET_PATH = BASE_DIR / "../ml/datasets/dataset_phishing.csv"
MODEL_PATH = BASE_DIR / "../ml/saved/phishing_model.pkl"
VECTORIZER_PATH = BASE_DIR / "../ml/saved/phishing_vectorizer.pkl"

