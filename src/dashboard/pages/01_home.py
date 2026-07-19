import streamlit as st

st.set_page_config(page_title="Home", layout="wide")

st.title("N100 Financial Intelligence Platform")
st.write("Welcome to the Home dashboard. Use the sidebar to navigate between screens.")

# Placeholder to test data loading
# from src.dashboard.utils.db import load_data
# df = load_data()
# st.write(df.head())