import requests
import os
import json
from datetime import datetime
from config import BASE_URL, RAWG_API_KEY


# Fazendo o request para a API:
def fetch_games(page=1, page_size=40):
    params = {
        "key": RAWG_API_KEY,
        "page": page,
        "page_size": page_size
    }

    try:
        response = requests.get(BASE_URL, params=params)
        response.raise_for_status()
        return response.json()

    except requests.exceptions.RequestException as e:
        print(f"Erro ao consumir API: {e}")
        return None



# Salvando o json com o resultado do request na pasta data/raw:
def save_raw_data(data):
    # Criando o nome do arquivo com timestamp:
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    filename = f"raw_games_{timestamp}.json"

    output_path = os.path.join("data", "raw", filename)
    os.makedirs(os.path.dirname(output_path), exist_ok=True)

    with open(output_path, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=4)

    print(f"Arquivo salvo em: {output_path}")
    
    return output_path



# Função que chama as duas funções anteriores e retorna o path 
# onde os dados brutos foram salvos:
def extract():
    data = fetch_games()
    path = save_raw_data(data)
    return path