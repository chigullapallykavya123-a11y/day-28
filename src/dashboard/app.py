import streamlit as st

# Set up the multi-page application
st.set_page_config(page_title="N100 Financial Intelligence Platform", layout="wide")

st.title("N100 Financial Intelligence Platform")

st.write("Welcome to the dashboard. Please select a page from the sidebar to begin.")

# Sidebar navigation is automatically handled by the 'pages/' directory in Streamlit
# Ensure your 8 screen files (01_home.py through 08_reports.py) are located in the 'pages/' folder.