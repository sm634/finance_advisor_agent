from agent.model_runner import LocalLLM
from agent.prompts.granite4_tiny_h_templates import categorize_transaction, test_prompt
from agent.tools.bank_statement_standardizer import categorize_description


def test_ollama_inference(prompt: str = test_prompt):

    llm = LocalLLM("granite4:tiny-h")
    response = llm.generate(prompt)
    print("Response from LLM:")
    print(response)
    return response


def test_column_standardizer():
    from agent.tools.bank_statement_standardizer import standardize_column_names
    import pandas as pd


    data = pd.read_csv("data/MonzoDataExport.csv")

    print("Original Columns:", data.columns.tolist())

    standardized_data = standardize_column_names(data, use_llm=False)

    print("Standardized Columns:", standardized_data.columns.tolist())
    breakpoint()

    return standardized_data


def test_categorize_transaction_description():

    description = "Starbucks Coffee Purchase"
    category = categorize_description(description)
    print(f"Transaction Description: {description}")
    print(f"Categorized as: {category}")
    return category