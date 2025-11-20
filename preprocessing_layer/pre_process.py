import pandas as pd
import os

data_files = os.listdir('data/')

def columns_standardizer(df_columns: list[str]) -> list[str]:
    cols = df_columns
    #### LLM TO STANDARDIZE COLUMN NAMES ####
    # 1. Date
    # 2. Time
    # 3. Name
    # 4. Amount
    # 5. Currency
    return cols

final_dfs = []
for file in data_files:
    df = pd.read_csv(os.path.join('data', file))
    print(df.head())
    print(df.columns)
    breakpoint()
    final_dfs.append(df)

final_df = pd.concat(final_dfs, ignore_index=True)

breakpoint()