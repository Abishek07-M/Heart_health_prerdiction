import streamlit as st
import pickle
import numpy as np

# Load trained model
model = pickle.load(open("model.pkl", "rb"))

st.set_page_config(
    page_title="Heart Disease Prediction",
    page_icon="❤️",
    layout="centered"
)

st.title("❤️ Heart Disease Prediction")
st.write("Enter the patient's details below to predict the likelihood of heart disease.")

# -----------------------------
# User Inputs
# -----------------------------
age = st.number_input("Age", 1, 120, 52)
sex = st.selectbox("Sex", ["Female", "Male"])
cp = st.selectbox(
    "Chest Pain Type (cp)",
    [0, 1, 2, 3],
    help="0=Typical Angina, 1=Atypical Angina, 2=Non-anginal Pain, 3=Asymptomatic"
)

trestbps = st.number_input("Resting Blood Pressure (mm Hg)", 80, 250, 120)
chol = st.number_input("Serum Cholesterol (mg/dl)", 100, 600, 200)
fbs = st.selectbox("Fasting Blood Sugar > 120 mg/dl", [0, 1])
restecg = st.selectbox("Resting ECG Results", [0, 1, 2])
thalach = st.number_input("Maximum Heart Rate Achieved", 60, 250, 150)
exang = st.selectbox("Exercise Induced Angina", [0, 1])
oldpeak = st.number_input("ST Depression (Oldpeak)", 0.0, 10.0, 1.0)
slope = st.selectbox("Slope of Peak Exercise ST Segment", [0, 1, 2])
ca = st.selectbox("Number of Major Vessels (0-3)", [0, 1, 2, 3])
thal = st.selectbox("Thalassemia", [0, 1, 2, 3])

# Convert Male/Female to numeric
sex = 1 if sex == "Male" else 0

# -----------------------------
# Prediction
# -----------------------------
if st.button("Predict"):

    input_data = np.array([[age,
                            sex,
                            cp,
                            trestbps,
                            chol,
                            fbs,
                            restecg,
                            thalach,
                            exang,
                            oldpeak,
                            slope,
                            ca,
                            thal]])

    prediction = model.predict(input_data)

    st.subheader("Prediction Result")

    if prediction[0] == 1:
        st.error("⚠️ The person is likely to have Heart Disease.")
    else:
        st.success("✅ The person is unlikely to have Heart Disease.")