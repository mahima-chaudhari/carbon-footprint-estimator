
import streamlit as st
import joblib
import pandas as pd

# Load trained model
model = joblib.load("../model/model.pkl")

# Page config
st.set_page_config(page_title="🛍️ Carbon Footprint Estimator", layout="centered")
st.title("🛍️ AI Carbon Footprint Estimator from Online Shopping")

st.markdown("Estimate your monthly CO₂ emissions based on your shopping habits.")

# ---- Input UI with Columns ----
col1, col2 = st.columns(2)

with col1:
    category = st.selectbox("🛒 Item Category", ["Electronics", "Clothing", "Groceries", "Books", "Beauty"])
    return_rate = st.slider("🔁 Return Rate (%)", 0, 100, 10)

with col2:
    delivery = st.radio("🚚 Delivery Type", ["Standard", "Express"])
    items = st.number_input("📦 Number of Items Ordered", 1, 100, 10)

# ---- Prediction ----
if st.button("🧠 Estimate CO₂ Emission"):
    input_df = pd.DataFrame([{
        "item_category": category,
        "delivery_type": delivery,
        "return_rate": return_rate,
        "items_ordered": items
    }])

    # Predict
    result = model.predict(input_df)[0]

    # ---- Display Results ----
    st.markdown(f"### 🌍 Estimated Carbon Emission: `{result:.2f}` kg CO₂")

    # Emission bar
    max_emission = 150  # max scale for bar
    st.progress(min(result / max_emission, 1.0))

    # Color-coded feedback
    if result > 100:
        st.error("⚠️ Very High Emission: Try to reduce express deliveries & returns.")
    elif result > 50:
        st.warning("🟠 Moderate: Room for improvement!")
    else:
        st.success("✅ Great job! Your shopping habits are eco-friendly 🌱")

    # ---- Smart Suggestions ----
    st.markdown("### 💡 Smart Suggestions:")

    if delivery == "Express":
        st.markdown("- 🚚 Try **Standard Delivery** to reduce emissions")
    if return_rate > 20:
        st.markdown("- 🔁 Reduce returns to save reverse-shipping impact")
    if category in ["Electronics", "Beauty"]:
        st.markdown("- ♻️ Recycle or donate old items responsibly")
    if result > 100:
        st.markdown("- 🌳 Consider **planting 2 trees** to offset your emissions")

# Footer
st.markdown("---")
st.caption("....")
