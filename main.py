from extract import extract
from transform import clean_dataframes, create_dataframes, create_derived_dataframes, load_raw_data
from load import save_to_parquet, load_all_to_database

def ETL_pipeline():
    # Extração dos dados:
    raw_path = extract()
    raw_data = load_raw_data(raw_path)

    # Transformação dos dados:
    dataframes = create_dataframes(raw_data)
    dataframes = create_derived_dataframes(dataframes)
    dataframes = clean_dataframes(dataframes)

    # Carregamento dos dados:
    save_to_parquet(dataframes)
     

def main():
    ETL_pipeline()
    load_all_to_database()
    
    
if __name__ == "__main__":
    main()