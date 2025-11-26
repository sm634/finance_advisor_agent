test_prompt = """How do you start a new business in the age of agentic AI? Provide a detailed step-by-step guide."""

def column_standardizer(cols: list[str]):
    col_string = ", ".join(str(cols))
    prompt_template = f"""Standardize the following bank statement column names: {col_string}. 
    Provide only the standardized column names as a list.
    Ensure the columns are renamed as follows:
    1. Date
    2. Time
    3. Name
    4. Amount
    5. Currency
    
    Standardized Columns:
    """
    return prompt_template


def categorize_transaction(description: str):
    return f"""Categorize the following transaction description into one of these categories: 
            'Groceries', 'Utilities and Bills', 'Entertainment', 'Dining or Take away', 'Transport', 'Holidays', 'Healthcare', 'Other'.
            Description: {description}
            Only return the category from the list.
            Category:"""
