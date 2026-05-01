import streamlit as st
import requests

# Replace this with your GitHub raw URL
JSON_API_URL = "https://raw.githubusercontent.com/Aparna123/Krishi-Sakhi--A-farmer-friendly-application/main/data.json"

# Fetch JSON data from GitHub
try:
    response = requests.get(JSON_API_URL)
    response.raise_for_status()
    soil_data = response.json()
except requests.exceptions.RequestException as e:
    st.error(f"Error fetching soil data: {e}")
    st.stop()

st.title("Soil Type & Crop Recommendations by Area")

# Step 1: Select State
state = st.selectbox("Select State", list(soil_data.keys()))

# Step 2: Select City/District
city = st.selectbox("Select City/District", list(soil_data[state].keys()))

# Step 3: Select Area
area = st.selectbox("Select Area", list(soil_data[state][city].keys()))

# Step 4: Show Soil and Crop Recommendation
if st.button("Show Soil & Crops"):
    info = soil_data[state][city][area]
    st.write(f"### Soil Type in {area}, {city}, {state}:")
    st.info(info['soil'])
    st.write("### Recommended Crops:")
    st.success(", ".join(info['crops']))

# Add a placeholder button for fetching location
st.subheader("Get My Location")
st.button("Fetch My Location")
