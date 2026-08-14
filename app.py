import streamlit as st
from pathlib import Path
import pandas as pd
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler

DATA_PATH = Path(__file__).with_name("placement.csv")

st.set_page_config(page_title="Placement Predictor", page_icon="🎓")

@st.cache_resource(show_spinner=False)
def load_model():
    data = pd.read_csv(DATA_PATH)
    model = make_pipeline(StandardScaler(), LogisticRegression(random_state=42))
    model.fit(data[["cgpa", "iq"]], data["placement"])
    return model

st.title("🎓 Placement Predictor")
st.write("Estimate placement likelihood from CGPA and IQ using a logistic-regression model.")

cgpa = st.number_input("CGPA", min_value=0.0, max_value=10.0, value=6.5, step=0.1)
iq = st.number_input("IQ", min_value=0.0, max_value=300.0, value=120.0, step=1.0)

if st.button("Predict", type="primary"):
    model = load_model()
    probability = float(model.predict_proba([[cgpa, iq]])[0][1])
    prediction = probability >= 0.5
    st.metric("Placement likelihood", f"{probability:.0%}")
    if prediction:
        st.success("Prediction: likely to be placed")
    else:
        st.warning("Prediction: less likely to be placed")

st.caption("Educational demonstration only — not a real hiring decision tool.")
