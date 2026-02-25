from extract import extract
from transform import clean_dataframes, create_dataframes, load_raw_data
from load import save_to_parquet

def main():
    raw_path = extract()
    raw_data = load_raw_data(raw_path)
    dataframes = create_dataframes(raw_data)
    dataframes = clean_dataframes(dataframes)
    save_to_parquet(dataframes)
    
if __name__ == "__main__":
    main()