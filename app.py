import streamlit as st

# Page Configuration
st.set_page_config(
    page_title="EcoWatt AI",
    page_icon="⚡",
    layout="wide"
)

# Header
st.title("⚡ EcoWatt AI")
st.subheader("Sustainable Energy Consumption Advisor")

st.markdown("---")

# User Inputs
st.header("Enter Your Energy Consumption Details")

electricity = st.number_input(
    "Monthly Electricity Consumption (kWh)",
    min_value=0,
    value=300
)

ac_hours = st.slider(
    "Daily AC Usage (Hours)",
    0,
    24,
    8
)

fans = st.number_input(
    "Number of Fans",
    min_value=0,
    value=4
)

led_bulbs = st.number_input(
    "Number of LED Bulbs",
    min_value=0,
    value=8
)

refrigerators = st.number_input(
    "Number of Refrigerators",
    min_value=0,
    value=1
)

# Analyze Button
if st.button("Generate AI Energy Report"):

    score = electricity

    if ac_hours > 6:
        score += 50

    if refrigerators > 1:
        score += 30

    if led_bulbs < 5:
        score += 20

    # Classification
    if score < 250:
        category = "Low Consumption"
        color = "🟢"
    elif score < 400:
        category = "Moderate Consumption"
        color = "🟡"
    else:
        category = "High Consumption"
        color = "🔴"

    recommendations = []

    if ac_hours > 6:
        recommendations.append(
            "Reduce AC temperature setting to 24°C."
        )

    if led_bulbs < 5:
        recommendations.append(
            "Switch to LED lighting."
        )

    if electricity > 300:
        recommendations.append(
            "Monitor high-energy appliances."
        )

    recommendations.append(
        "Turn off unused appliances."
    )

    recommendations.append(
        "Use natural daylight whenever possible."
    )

    saving = round(electricity * 0.15)

    st.markdown("---")

    st.header(" Energy Consumption Report")

    st.metric("Energy Score", score)

    st.write(
        f"### Category: {color} {category}"
    )

    st.write(
        f"### Estimated Monthly Saving: {saving} kWh"
    )

    st.header(" AI Recommendations")

    for rec in recommendations:
        st.success(rec)

    st.header("🌱 Sustainability Impact")

    st.info(
        "Following these recommendations can reduce energy usage by approximately 15-20% and lower carbon emissions."
    )

    st.balloons()