import os
from dotenv import load_dotenv

load_dotenv()

RAWG_API_KEY = os.getenv("RAWG_API_KEY")

if not RAWG_API_KEY:
    raise ValueError("RAWG_API_KEY não encontrada.")

BASE_URL = "https://api.rawg.io/api/games"