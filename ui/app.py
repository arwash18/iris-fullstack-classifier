import os
import requests
import streamlit as st

st.set_page_config(page_title="Iris Classifier")
API_URL = os.getenv("API_URL", "http://api:8000")

st.title("Iris Species Classifier")

sepal_length = st.number_input("Sepal Length (cm)", value=5.1, step=0.1)
sepal_width = st.number_input("Sepal Width (cm)", value=3.5, step=0.1)
petal_length = st.number_input("Petal Length (cm)", value=1.4, step=0.1)
petal_width = st.number_input("Petal Width (cm)", value=0.2, step=0.1)

if st.button("Predict"):
    payload = {
        "sepal_length": sepal_length,
        "sepal_width": sepal_width,
        "petal_length": petal_length,
        "petal_width": petal_width,
    }
    res = requests.post(f"{API_URL}/predict", json=payload, timeout=10)
    res.raise_for_status()
    data = res.json()
    species = (
        data.get("prediction")
        or data.get("species")
        or data.get("predicted_class")
        or data.get("class")
        or data
    )
    st.success(f"Predicted Species: {species}")
