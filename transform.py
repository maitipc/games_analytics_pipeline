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
				"platform_name": platform["name"],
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
				"count": r["count"],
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
				"id": genres["id"],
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
				"id": tags["id"],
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
		"game_platform": game_platform_df,
		"rating_types": rating_types_df,
		"game_ratings": game_ratings_df,
		"genres": genres_df,
		"game_genres": game_genres_df,
		"tags": tags_df,
		"game_tags": game_tags_df
	}

# Limpando os dataframes, convertendo os dados para os tipos corretos 
def clean_dataframes(dataframes):
	games = dataframes["games"]

	games["released"] = pd.to_datetime(games["released"], errors="coerce")
	games["rating"] = pd.to_numeric(games["rating"], errors="coerce")
	games["metacritic"] = pd.to_numeric(games["metacritic"], errors="coerce")
	games["added"] = pd.to_numeric(games["added"], errors="coerce")
	games["yet"] = pd.to_numeric(games["yet"], errors="coerce")
	games["owned"] = pd.to_numeric(games["owned"], errors="coerce")
	games["beaten"] = pd.to_numeric(games["beaten"], errors="coerce")
	games["toplay"] = pd.to_numeric(games["toplay"], errors="coerce")
	games["dropped"] = pd.to_numeric(games["dropped"], errors="coerce")
	games["playing"] = pd.to_numeric(games["playing"], errors="coerce")

	dataframes["games"] = games

	return dataframes