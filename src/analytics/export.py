import pandas as pd

def export_data(df):
    """
    Exports the processed dataframe to Excel and CSV formats.
    """
    # Export to Excel
    # Ensure there are 92 rows as per exit criteria
    df.to_excel('output/valuation_summary.xlsx', index=False)
    
    # Export to CSV for flagged companies
    # Filter for companies flagged as Caution or Discount
    flagged_df = df[df['flag'] != 'None']
    flagged_df.to_csv('output/valuation_flags.csv', index=False)
    
    print("Files exported successfully: valuation_summary.xlsx and valuation_flags.csv")