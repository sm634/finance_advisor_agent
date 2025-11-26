import pandas as pd
from agent.model_runner import LocalLLM
from agent.prompts.granite4_tiny_h_templates import column_standardizer, categorize_transaction


import re
from typing import Dict, List, Optional


def standardize_column_names(df: pd.DataFrame, use_llm: bool = False) -> pd.DataFrame:
    """
    Standardises DataFrame column names to a predefined set and returns a
    DataFrame containing only those columns.

    Target Columns: 'Date', 'Time', 'Name', 'Amount', 'Currency'

    Args:
        df: The input pandas DataFrame.

    Returns:
        A new DataFrame with columns renamed and filtered to the standard set.
    """
    
    if use_llm:
        cols = df.columns.tolist()
        llm = LocalLLM("granite4:tiny-h")
        
        prompt_template = column_standardizer(cols)
        # Generate standardized column names using LLM
        response = llm.generate(prompt_template)
        standardized_cols = [col.strip() for col in response.split(",")]


        #### LLM TO STANDARDIZE COLUMN NAMES ####
        # 1. Date
        # 2. Time
        # 3. Name
        # 4. Amount
        # 5. Currency
        return cols
    
    else: 
        # Define the target standard names
        target_names = ['Date', 'Time', 'Name', 'Amount', 'Currency', 'Description']
        
        # Heuristic mapping dictionary: {Standard_Name: [list of common variations/patterns]}
        # The function uses regex for flexible matching.
        mapping_patterns: Dict[str, List[str]] = {
            'Date': [r'date', r'invoice date', r'transaction date', r'dt'],
            'Time': [r'time', r'trans time', r'hr'],
            'Name': [r'name', r'client', r'customer', r'description', r'item'],
            'Amount': [r'amount', r'value', r'price', r'total', r'cost', r'amt'],
            'Currency': [r'currency', r'ccy', r'curr'],
            'Description': [r'description', r'details', r'note']
        }

        # Prepare input columns for matching (lowercase and strip whitespace)
        clean_cols_map = {col: col.strip().lower() for col in df.columns}
        
        found_columns: Dict[str, str] = {}
        used_original_cols: set = set()

        for standard_name in target_names:
            patterns = mapping_patterns[standard_name]
            
            # Iterate through patterns to find the first match in the original DataFrame columns
            for pattern in patterns:
                # Check the cleaned input column names against the regex pattern
                for original_col, cleaned_col in clean_cols_map.items():
                    # Ensure we haven't already used this original column for another standard name
                    if original_col not in used_original_cols and re.search(pattern, cleaned_col):
                        found_columns[standard_name] = original_col
                        used_original_cols.add(original_col)
                        # Break from the pattern loop once a match is found for this standard name
                        break 
                # Break from the standard name loop if a column has been successfully found and mapped
                if standard_name in found_columns:
                    break

        # Select and rename columns in the original DataFrame
        # We use a list comprehension to ensure the order of columns in the output 
        # matches the target_names order: [Date, Time, Name, Amount, Currency]
        columns_to_keep = [found_columns[name] for name in target_names if name in found_columns]
        
        # Create a new DataFrame with only the matched columns
        output_df = df[columns_to_keep].copy()

        # Rename the columns to the standard names
        # Create a dictionary for renaming: {Original_Name: Standard_Name}
        rename_map = {original: standard for standard, original in found_columns.items()}
        output_df.rename(columns=rename_map, inplace=True)

        return output_df

def categorize_description(description: str, use_llm: bool = True) -> str:
    
    if use_llm:
        llm = LocalLLM("granite4:tiny-h")

        prompt = categorize_transaction(description)
        response = llm.generate(prompt)
        return response.strip()


def categorize_transactions(df: pd.DataFrame) -> pd.DataFrame:
    """
    Categorizes transactions in the DataFrame using an LLM.

    Args:
        df: The input pandas DataFrame with transaction data.
    Returns:
        A new DataFrame with an additional 'Category' column.
    """

    df['Category'] = df['Name'].apply(categorize_description)
    return df
