# Placement Predictor

A Streamlit app that predicts placement likelihood from CGPA and IQ.

## Run locally

```powershell
py -m pip install -r requirements.txt
streamlit run app.py
```

## Deploy to Streamlit Community Cloud

1. Create a new GitHub repository and upload every file in this folder.
2. Go to https://share.streamlit.io/ and sign in with GitHub.
3. Select **Create app**, choose the repository and branch, and set the entry point to `app.py`.
4. Click **Deploy**. Streamlit will provide a public URL.
5. https://first-project-c8nmxy8r88nlvthwjd5qeg.streamlit.app/

The app trains the small model from `placement.csv` automatically at startup, so a saved model file is not needed. `train_model.py` is included only if you later want to export a model artifact.
