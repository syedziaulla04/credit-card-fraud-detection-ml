import streamlit as st
import joblib
import numpy as np
import os

# Paths to model and scaler (update path if needed)
MODEL_PATH = os.path.join("models", "fraud_model.pkl")
SCALER_PATH = os.path.join("models", "scaler.pkl")

# Load model and scaler
model = joblib.load(MODEL_PATH)
scaler = joblib.load(SCALER_PATH)

st.title("💳 Credit Card Fraud Detection System")
st.write("""
Paste all feature values **comma-separated** (e.g., `0.0, -1.3, 0.5, ...`) in the box below.
The number of values must match the model's expected features.
""")

# Text input for all features in 1 go
input_text = st.text_area("Enter all features here:")

if st.button("Predict"):
    try:
        # Convert input string to list of floats
        feature_list = [float(x.strip()) for x in input_text.split(",")]
        
        # Check length
        if len(feature_list) != model.n_features_in_:
            st.error(f"❌ Number of features entered ({len(feature_list)}) does not match model expectation ({model.n_features_in_}).")
        else:
            # Convert to numpy array and scale
            features = np.array(feature_list).reshape(1, -1)
            features_scaled = scaler.transform(features)
            
            # Predict
            prediction = model.predict(features_scaled)
            if prediction[0] == 1:
                st.error("⚠️ Fraudulent Transaction Detected!")
            else:
                st.success("✅ Transaction is Normal")
    except ValueError:
        st.error("❌ Invalid input! Make sure all values are numeric and comma-separated.")