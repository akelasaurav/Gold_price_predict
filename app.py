import streamlit as st
import pandas as pd
import joblib

# ==================================================
# Page Configuration
# ==================================================
st.set_page_config(
    page_title="Gold Price Prediction",
    page_icon="💰",
    layout="centered"
)

# ==================================================
# Load Model & Scaler
# ==================================================
@st.cache_resource
def load_artifacts():
    model = joblib.load("gold_price_rf_model.pkl")
    scaler = joblib.load("gold_price_scaler.pkl")
    return model, scaler

model, scaler = load_artifacts()

# ==================================================
# App Header
# ==================================================
st.title("💰 Gold Price Prediction System")
st.write(
    "This application predicts **Gold Prices** using a trained "
    "**Random Forest Regression model** based on market indicators."
)

st.divider()

# ==================================================
# Sidebar Inputs
# ==================================================
st.sidebar.header("Market Indicators")

eur_usd = st.sidebar.number_input("EUR/USD Exchange Rate", value=1.10, step=0.01)
slv = st.sidebar.number_input("Silver ETF (SLV)", value=25.0, step=0.1)
spx = st.sidebar.number_input("S&P 500 Index (SPX)", value=4500.0, step=10.0)
uso = st.sidebar.number_input("Oil ETF (USO)", value=70.0, step=0.1)

# ==================================================
# Create Input DataFrame
# ==================================================
input_df = pd.DataFrame({
    "EUR/USD": [eur_usd],
    "SLV": [slv],
    "SPX": [spx],
    "USO": [uso]
})

# ==================================================
# Align Feature Order (CRITICAL FIX)
# ==================================================
expected_features = scaler.feature_names_in_
input_df = input_df[expected_features]

# ==================================================
# Prediction
# ==================================================
st.subheader("Prediction Result")

if st.button("Predict Gold Price"):
    input_scaled = scaler.transform(input_df)
    prediction = model.predict(input_scaled)[0]

    st.success(f"💎 **Predicted Gold Price:** {prediction:,.2f}")

    with st.expander("Model Input"):
        st.dataframe(input_df)

st.divider()

# ==================================================
# Footer
# ==================================================
st.caption(
    "Machine Learning Regression Project | Random Forest | Streamlit Deployment"
)
