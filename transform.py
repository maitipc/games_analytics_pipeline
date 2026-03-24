import json
import pandas as pd

# Carregando os dados brutos e retornando
def load_raw_data(raw_path):
	with open(raw_path, "r", encoding="utf-8") as f:
		raw_data = json.load(f)

	return raw_data["results"]

# Criando os dataframes a partir dos dados brutos, de acordo com a modelagem definida:
def create_dataframes(games_raw):

	# Games Dataframe:
	games_records = []

	for game in games_raw:
		games_records.append({
			"game_id": game["id"],
			"name": game["name"],
			"released": game["released"],
			"rating": game["rating"],
			"metacritic": game["metacritic"],
			"added": game["added"],
			"yet": game["added_by_status"]["yet"],
			"owned": game["added_by_status"]["owned"],
			"beaten": game["added_by_status"]["beaten"],
			"toplay": game["added_by_status"]["toplay"],
			"dropped": game["added_by_status"]["dropped"],
			"playing": game["added_by_status"]["playing"]
		})

	games_df = pd.DataFrame(games_records)

	# Platforms Dataframe:
	platforms_records = []
	game_platform_records = [] # Dataframe de relacionamento N:N -> Game:Platforms

	for game in games_raw:
		for p in game["platforms"]:
			platform = p["platform"]

			platforms_records.append({
				"platform_id": platform["id"],
				"name": platform["name"],
				"games_count": platform["games_count"]
			})

			game_platform_records.append({
				"game_id": game["id"],
				"platform_id": platform["id"]
			})

	platforms_df = pd.DataFrame(platforms_records).drop_duplicates()
	game_platform_df = pd.DataFrame(game_platform_records)

	# Rating_Types Dataframe:
	rating_types_records = []
	game_ratings_records = [] # Dataframe de relacionamento N:N -> Game:Rating_Types, adicionando count e percent para cada tipo de avaliação por jogo

	for game in games_raw:
		for r in game["ratings"]:
			rating_types_records.append({
				"rating_type_id": r["id"],
				"title": r["title"]
			})

			game_ratings_records.append({
				"game_id": game["id"],
				"rating_type_id": r["id"],
				"games_count": r["count"],
				"percent": r["percent"]
			})

	rating_types_df = pd.DataFrame(rating_types_records).drop_duplicates()
	game_ratings_df = pd.DataFrame(game_ratings_records)

	# Genres Dataframe:
	genres_records = []
	game_genres_records = [] # Dataframe de relacionamento N:N -> Game:Genres

	for game in games_raw:
		for genres in game["genres"]:
			genres_records.append({
				"genre_id": genres["id"],
				"name": genres["name"],
				"games_count": genres["games_count"]
			})

			game_genres_records.append({
				"game_id": game["id"],
				"genre_id": genres["id"]
			})

	genres_df = pd.DataFrame(genres_records).drop_duplicates()
	game_genres_df = pd.DataFrame(game_genres_records)

	# Tags Dataframe:
	tags_records = []
	game_tags_records = [] # Dataframe de relacionamento N:N -> Game:Tags

	for game in games_raw:
		for tags in game["tags"]:
			tags_records.append({
				"tag_id": tags["id"],
				"name": tags["name"],
				"games_count": tags["games_count"]
			})

			game_tags_records.append({
				"game_id": game["id"],
				"tag_id": tags["id"]
			})

	tags_df = pd.DataFrame(tags_records).drop_duplicates()
	game_tags_df = pd.DataFrame(game_tags_records)

	return {
		"games": games_df,
		"platforms": platforms_df,
		"game_platforms": game_platform_df,
		"rating_types": rating_types_df,
		"game_ratings": game_ratings_df,
		"genres": genres_df,
		"game_genres": game_genres_df,
		"tags": tags_df,
		"game_tags": game_tags_df
	}

# Criando dataframes derivados de Games
def create_derived_dataframes(dataframes):
	games_base = dataframes["games"]
 
	# Games Dataframe:
	games_df = games_base[["game_id", "name", "released"]]
	dataframes["games"] = games_df

	# Game_Metrics Dataframe:
	game_metrics_df = games_base[["game_id", "rating", "metacritic", "added", "yet", "owned", "beaten", "toplay", "dropped", "playing"]]
 
	# Adicionando métricas derivadas:
	game_metrics_df = game_metrics_df.copy() # Para evitar erro de SettingWithCopyWarning
	game_metrics_df["completion_rate"] = game_metrics_df["beaten"] / (game_metrics_df["owned"] + 1e-8) # Evitando divisão por zero, adicionando uma pequena constante ao denominador
	game_metrics_df["drop_rate"] = game_metrics_df["dropped"] / (game_metrics_df["owned"] + 1e-8) # Evitando divisão por zero, adicionando uma pequena constante ao denominador
	game_metrics_df["engagement_score"] = game_metrics_df["playing"] + game_metrics_df["beaten"]	
                                                          
	dataframes["game_metrics"] = game_metrics_df

	return dataframes

# Limpando os dataframes, convertendo os dados para os tipos corretos 
def clean_dataframes(dataframes):
    # Games
	games = dataframes["games"]
	
	games["released"] = pd.to_datetime(games["released"], errors="coerce").dt.date
	
	dataframes["games"] = games
	
	# Game_Metrics
	game_metrics = dataframes["game_metrics"]

	game_metrics["rating"] = pd.to_numeric(game_metrics["rating"], errors="coerce")
	game_metrics["metacritic"] = pd.to_numeric(game_metrics["metacritic"], errors="coerce")
	game_metrics["added"] = pd.to_numeric(game_metrics["added"], errors="coerce")
	game_metrics["yet"] = pd.to_numeric(game_metrics["yet"], errors="coerce")
	game_metrics["owned"] = pd.to_numeric(game_metrics["owned"], errors="coerce")
	game_metrics["beaten"] = pd.to_numeric(game_metrics["beaten"], errors="coerce")
	game_metrics["toplay"] = pd.to_numeric(game_metrics["toplay"], errors="coerce")
	game_metrics["dropped"] = pd.to_numeric(game_metrics["dropped"], errors="coerce")
	game_metrics["playing"] = pd.to_numeric(game_metrics["playing"], errors="coerce")
	game_metrics["engagement_score"] = pd.to_numeric(game_metrics["engagement_score"], errors="coerce")
	
	# Arredondando completion_rate e drop_rate para 2 casas decimais
	game_metrics["completion_rate"] = pd.to_numeric(game_metrics["completion_rate"].round(2), errors="coerce")
	game_metrics["drop_rate"] = pd.to_numeric(game_metrics["drop_rate"].round(2), errors="coerce")

	dataframes["game_metrics"] = game_metrics

	return dataframes