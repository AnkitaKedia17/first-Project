from pathlib import Path
import pandas as pd
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
import joblib

BASE_DIR = Path(__file__).parent
data = pd.read_csv(BASE_DIR / "placement.csv")
data = data.loc[:, ["cgpa", "iq", "placement"]]

model = make_pipeline(StandardScaler(), LogisticRegression(random_state=42))
model.fit(data[["cgpa", "iq"]], data["placement"])
joblib.dump(model, BASE_DIR / "placement_pipeline.joblib")

print("Saved placement_pipeline.joblib")
