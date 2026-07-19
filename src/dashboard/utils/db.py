import streamlit as st
import pandas as pd

@st.cache_data
def load_data():
    """
    Loads valuation data and cleans it to prevent crashes.
    """
    # Load your data
    df = pd.read_csv('data/valuation_data.csv') 
    
    # Apply cleaning logic immediately
    df = df.fillna("N/A")
    
    return df

def get_company_data(ticker):
    """
    Fetches data for a specific ticker and ensures no None/NaN values remain.
    """
    df = load_data()
    company_data = df[df['ticker'] == ticker]
    
    if company_data.empty:
        return "N/A"
        
    return company_data