import streamlit as st
import pickle
import numpy as np

# Load trained model
with open("model/crop_model.pkl", "rb") as f:
    model = pickle.load(f)

# Sample crop price data (₹ per ton or unit)
crop_price = {
    "rice": 2200,
    "wheat": 2100,
    "maize": 1800,
    "cotton": 6000,
    "sugarcane": 3000,
    "mango": 8000,
    "banana": 4000
}

# Predict best crop
def predict_crop(data):
    data = np.array(data).reshape(1, -1)
    prediction = model.predict(data)
    return prediction[0]

# Recommend top profitable crops
def recommend_crop(data):
    data = np.array(data).reshape(1, -1)
    probs = model.predict_proba(data)[0]
    crops = model.classes_

    crop_profit = []

    for i in range(len(crops)):
        crop = crops[i]
        probability = probs[i]
        price = crop_price.get(crop, 2000)

        score = probability * price
        crop_profit.append((crop, score))

    crop_profit.sort(key=lambda x: x[1], reverse=True)

    return crop_profit[:3]


# ---------------- UI ---------------- #

st.set_page_config(page_title="Smart Agriculture AI", layout="centered")

st.title("🌱 Smart Agriculture AI System")
st.write("Predict the best and most profitable crop based on soil and weather data")

# Inputs
N = st.number_input("Nitrogen (N)", min_value=0)
P = st.number_input("Phosphorus (P)", min_value=0)
K = st.number_input("Potassium (K)", min_value=0)
temperature = st.number_input("Temperature (°C)")
humidity = st.number_input("Humidity (%)")
ph = st.number_input("pH Value")
rainfall = st.number_input("Rainfall (mm)")

if st.button("Predict Crop"):

    input_data = [N, P, K, temperature, humidity, ph, rainfall]

    best_crop = predict_crop(input_data)
    top_crops = recommend_crop(input_data)

    st.success(f"🌾 Best Crop: {best_crop}")

    st.subheader("💰 Top 3 Profitable Crops")
    for crop, score in top_crops:
        st.write(f"{crop} (score: {round(score,2)})")