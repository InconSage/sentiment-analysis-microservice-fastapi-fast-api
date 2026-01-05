import numpy as np
import pandas as pd
import pickle
from pathlib import Path
from tensorflow.keras.models import load_model

sentiment_map={
    0:"Negative",
    1:"Neutral",
    2:"Positive"
}

# ------------------------------------------------------------------
# Paths
# ------------------------------------------------------------------
BASE_DIR = Path(__file__).resolve().parent
MODEL_PATH = BASE_DIR / "sentiment_mode_api.keras"
PREPROCESSOR_PATH = BASE_DIR / "preprocessor.pkl"

# ------------------------------------------------------------------
# Load ONCE (important)
# ------------------------------------------------------------------
sentiment_model = load_model(MODEL_PATH)

with open(PREPROCESSOR_PATH, "rb") as f:
    preprocessor = pickle.load(f)

# ------------------------------------------------------------------
# Predict
# ------------------------------------------------------------------
def predict_sentiment(text_content: str) -> int:
    df = pd.DataFrame([{
        "text": text_content,
        "text_size": len(text_content)
    }])

    # 🚨 transform ONLY
    X_transformed = preprocessor.transform(df)

    probs = sentiment_model.predict(X_transformed)
    sentiment_key=int(np.argmax(probs, axis=1)[0])
    sentiment_str=sentiment_map.get(sentiment_key)
    return sentiment_str
