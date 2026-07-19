import pandas as pd

def calculate_valuation_metrics(df):
    """
    Calculates FCF yield and determines overvaluation status.
    Assumes input dataframe has 'free_cash_flow', 'market_cap', and 'fair_value' columns.
    """
    # Calculate FCF Yield
    df['fcf_yield'] = df['free_cash_flow'] / df['market_cap']
    
    # Simple overvaluation logic: True if current price > fair value
    df['is_overvalued'] = df['current_price'] > df['fair_value']
    
    # Handle NaN values to ensure they display 'N/A' as per exit criteria
    df = df.fillna("N/A")
    
    return df

def flag_companies(df):
    """
    Identifies 'Caution' and 'Discount' flagged companies for output.
    """
    # Example logic: Flag for Discount if FCF yield is high and undervalued
    df['flag'] = 'None'
    df.loc[(df['is_overvalued'] == False) & (df['fcf_yield'] > 0.05), 'flag'] = 'Discount'
    df.loc[df['is_overvalued'] == True, 'flag'] = 'Caution'
    
    return df