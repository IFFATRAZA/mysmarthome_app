import streamlit as st
import matplotlib.pyplot as plt
import pandas as pd

# ----------------- PAGE CONFIG -----------------
st.set_page_config(page_title="Smart Home Energy Forecasting", layout="centered")

# ----------------- CUSTOM STYLING -----------------
st.markdown("""
    <style>
    body, .stApp {
        background-color: black;
        color: white;
    }
    .css-1wa3eu0 {  /* target selectbox text */
        color: black !important;
    }
    </style>
""", unsafe_allow_html=True)

st.markdown("<h1 style='text-align: center;'>🔋 Smart Home Energy Forecasting</h1>", unsafe_allow_html=True)

# ----------------- SESSION STATE INIT -----------------
if 'page' not in st.session_state:
    st.session_state.page = 'login'
if 'is_logged_in' not in st.session_state:
    st.session_state.is_logged_in = False
if 'usage' not in st.session_state:
    st.session_state.usage = 0

# ----------------- LOGIN / SIGNUP PAGE -----------------
if st.session_state.page == 'login':
    st.subheader("Login / Sign Up")
    username = st.text_input("Username")
    password = st.text_input("Password", type="password")

    if st.button("Login / Sign Up"):
        if username and password:
            st.success(f"Welcome, {username}!")
            st.session_state.is_logged_in = True
            st.session_state.page = 'appliance'
        else:
            st.error("Please enter both username and password.")

# ----------------- APPLIANCE USAGE PAGE -----------------
elif st.session_state.page == 'appliance':
    st.subheader("Appliance Usage")

    appliance = st.selectbox("Select Appliance", [
        'Air Conditioning', 'Computer', 'Dishwasher', 'Fridge', 'Heater',
        'Lights', 'Microwave', 'Oven', 'TV', 'Washing Machine'
    ])
    usage = st.slider("Power Usage in kWh", 0.0, 10.0, 1.0)

    st.markdown(f"**Appliance:** `{appliance}`")
    st.markdown(f"**Estimated Usage:** `{usage} kWh`")

    if st.button("Next: Weather & Season"):
        st.session_state.usage = usage
        st.session_state.page = 'weather'

# ----------------- WEATHER + SEASON PAGE -----------------
elif st.session_state.page == 'weather':
    st.subheader("Season & Weather Forecast")

    season = st.selectbox("Select Season", ['Fall', 'Spring', 'Summer', 'Winter'])

    with st.expander("🎯 Click to view forecast details for selected season"):
        st.markdown(f"**Selected Season:** `{season}`")
        temp = st.slider("Today's Average Temperature (°C)", -10, 50, 25)
        st.markdown(f"**Temperature:** `{temp}°C`")

        st.write("### Sample Energy Forecast (kWh)")
        fig, ax = plt.subplots()
        ax.plot([1, 2, 3, 4, 5], [st.session_state.usage + i*0.2 for i in range(5)], marker='o')
        ax.set_xlabel("Next 5 Hours")
        ax.set_ylabel("kWh")
        st.pyplot(fig)

    if st.button("Proceed to Cost Calculator"):
        st.session_state.page = 'cost'

# ----------------- COST CALCULATOR PAGE -----------------
elif st.session_state.page == 'cost':
    st.subheader("Total Cost Calculator")

    unit_cost = st.number_input("Enter cost per unit (₹/kWh)", min_value=0.0, value=6.5)
    total_cost = st.session_state.usage * unit_cost
    st.markdown(f"### 🔢 Total Energy Cost: ₹{total_cost:.2f}")

    if total_cost > 500:
        st.error("⚠️ Alert: Your energy cost is exceeding ₹500!")

    if st.button("Start Again"):
        st.session_state.page = 'login'
        st.session_state.usage = 0
