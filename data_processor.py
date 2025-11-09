# data_processor.py

import pandas as pd
import numpy as np
import os

def load_data(file_path):
    """Loads a CSV file into a Pandas DataFrame."""
    if not os.path.exists(file_path):
        print(f"Error: Input file not found at {file_path}")
        return None
    try:
        df = pd.read_csv(file_path)
        print(f"Successfully loaded {len(df)} records.")
        return df
    except Exception as e:
        print(f"Error loading CSV: {e}")
        return None

def clean_and_transform(df):
    """Performs common data cleansing and transformation steps."""
    if df is None:
        return None

    print("\n--- Starting Data Cleansing ---")

    # 1. Standardize column names (A common cleansing step)
    df.columns = df.columns.str.lower().str.replace(' ', '_')

    # 2. Handle missing/null values (Replacing NaT in 'join_date')
    df['join_date'] = df['join_date'].fillna('N/A - Missing Date')

    # 3. Create a derived metric (Transformation)
    df['email_domain'] = df['email'].apply(lambda x: x.split('@')[-1] if isinstance(x, str) else 'UNKNOWN')

    # 4. Filter for specific condition (Process Logic)
    df = df[df['status'] == 'Active']

    print(f"--- Cleansing Complete. Remaining Active records: {len(df)} ---")
    return df

def save_data(df, output_path='cleaned_output.csv'):
    """Saves the processed DataFrame to a new CSV file."""
    if df is not None:
        df.to_csv(output_path, index=False)
        print(f"\nSaved cleaned data to {output_path}")

if __name__ == '__main__':
    INPUT_FILE = 'sample_input.csv'

    # Run the full pipeline
    data_frame = load_data(INPUT_FILE)
    cleaned_df = clean_and_transform(data_frame)
    save_data(cleaned_df)
