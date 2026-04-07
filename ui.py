import streamlit as st
import requests

API_URL = "https://Jaswin-27-life-simulator.hf.space"

st.title("🎮 Life Simulator")

# Initialize session state
if "state" not in st.session_state:
    res = requests.post(f"{API_URL}/reset")
    st.session_state.state = res.json()

state = st.session_state.state

st.subheader("📊 Current State")
st.write(state)

# Buttons
col1, col2, col3 = st.columns(3)

if col1.button("💼 Work"):
    res = requests.post(f"{API_URL}/step", json={"action": "work"})
    st.session_state.state = res.json()

if col2.button("😴 Rest"):
    res = requests.post(f"{API_URL}/step", json={"action": "rest"})
    st.session_state.state = res.json()

if col3.button("🎮 Play"):
    res = requests.post(f"{API_URL}/step", json={"action": "play"})
    st.session_state.state = res.json()

# Refresh state
st.write("### 🔄 Updated State")
st.write(st.session_state.state)

# Reset button
if st.button("🔁 Reset Game"):
    res = requests.post(f"{API_URL}/reset")
    st.session_state.state = res.json()