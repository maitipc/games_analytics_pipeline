import os
import pandas as pd
import sqlite3

# Salvando os dados limpos em formato Parquet
def save_to_parquet(dataframes, base_path="data/processed"):
    for name, df in dataframes.items():
        table_path = os.path.join(base_path, name)
        os.makedirs(table_path, exist_ok=True)

        file_path = os.path.join(table_path, "data.parquet")
        df.to_parquet(file_path, index=False)

        print(f"{name} salvo em {file_path}")
                
        
# Criando conexão com o SQLite
def create_connection(db_path="data/database.db"):
    conn = sqlite3.connect(db_path)
    conn.execute("PRAGMA foreign_keys = ON;")
    return conn

# Transferindo parquet para a respectiva tabela no banco de dados
def load_parquet_to_table(conn, table_name, base_path="data/processed"):
    file_path = os.path.join(base_path, table_name, "data.parquet")
    
    if not os.path.exists(file_path):
        raise FileNotFoundError(f"{file_path} não encontrado.")

    df = pd.read_parquet(file_path)
    df = df.drop_duplicates() # Evitar duplicatas antes de carregar para o banco de dados   
    
    if table_exists(conn, table_name):
            # Tabela existe → insere os dados
            df.to_sql(table_name, conn, if_exists="append", index=False)
            print(f"{table_name} existente, carregada com ({len(df)} linhas).")
    else:
            # Tabela não existe → cria e insere os dados
            df.to_sql(table_name, conn, if_exists="fail", index=False)
            print(f"{table_name} criada e carregada com {len(df)} linhas.")
    
    conn.commit()

    print(f"{table_name} transferido para o banco de dados.")

def table_exists(conn, table_name):
    query = "SELECT name FROM sqlite_master WHERE type='table' AND name=?;"
    cursor = conn.execute(query, (table_name,))
    return cursor.fetchone() is not None
    
# Transferindo todas as tabelas
def load_all_to_database(base_path="data/processed"):
    conn = create_connection()
    
    load_order = [
        "games",
        "tags",
        "platforms",
        "genres",
        "rating_types",
        "game_metrics",
        "game_ratings",
        "game_tags",
        "game_platforms",
        "game_genres"
    ]
    
    for table_name in load_order:
        load_parquet_to_table(conn, table_name, base_path)
       
    conn.close()   
    
    print("Todos os dados foram carregados para o banco.")
       