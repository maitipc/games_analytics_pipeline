import os

# Salvando os dados limpos em formato Parquet
def save_to_parquet(dataframes, base_path="data/processed"):
    for name, df in dataframes.items():
        table_path = os.path.join(base_path, name)
        os.makedirs(table_path, exist_ok=True)

        file_path = os.path.join(table_path, "data.parquet")
        df.to_parquet(file_path, index=False)

        print(f"{name} salvo em {file_path}")