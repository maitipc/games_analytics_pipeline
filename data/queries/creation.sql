-- Criação das tabelas Dimensão:

CREATE TABLE "games" (
	"game_id"	INTEGER,
	"name"	TEXT,
	"released"	INTEGER,
	PRIMARY KEY("game_id")
);

CREATE TABLE "genres" (
	"genre_id"	INTEGER,
	"name"	TEXT,
	"games_count"	INTEGER,
	PRIMARY KEY("genre_id")
);

CREATE TABLE "platforms" (
	"platform_id"	INTEGER,
	"name"	TEXT,
	"games_count"	INTEGER,
	PRIMARY KEY("platform_id")
);

CREATE TABLE "rating_types" (
	"rating_type_id"	INTEGER,
	"title"	TEXT,
	PRIMARY KEY("rating_type_id")
);

CREATE TABLE "tags" (
	"tag_id"	INTEGER,
	"name"	TEXT,
	"games_count"	INTEGER,
	PRIMARY KEY("tag_id")
);

-- Criação das Tabelas de Relacionamento (N:N):

CREATE TABLE game_genres (
    game_id INTEGER,
    genre_id INTEGER,
    PRIMARY KEY (game_id, genre_id),
    FOREIGN KEY (game_id) REFERENCES Games(game_id),
    FOREIGN KEY (genre_id) REFERENCES Genres(genre_id)
);

CREATE TABLE game_platforms (
    game_id INTEGER,
    platform_id INTEGER,
    PRIMARY KEY (game_id, platform_id),
    FOREIGN KEY (game_id) REFERENCES Games(game_id),
    FOREIGN KEY (platform_id) REFERENCES Platforms(platform_id)
);

CREATE TABLE game_tags (
    game_id INTEGER,
    tag_id INTEGER,
    PRIMARY KEY (game_id, tag_id),
    FOREIGN KEY (game_id) REFERENCES Games(game_id),
    FOREIGN KEY (tag_id) REFERENCES Tags(tag_id)
);

-- Criação das Tabelas Fato:

CREATE TABLE game_metrics (
    game_id INTEGER PRIMARY KEY,
    rating NUMERIC,
    metacritic INTEGER,
    added INTEGER,
    yet INTEGER,
    owned INTEGER,
    beaten INTEGER,
    toplay INTEGER,
    dropped INTEGER,
    playing INTEGER,
    completion_rate NUMERIC,
    drop_rate NUMERIC,
    engagement_score INTEGER,
    FOREIGN KEY (game_id) REFERENCES Games(game_id)
);

CREATE TABLE game_ratings (
    game_id INTEGER,
    rating_type_id INTEGER,
    games_count INTEGER,
    percent NUMERIC,
    PRIMARY KEY (game_id, rating_type_id),
    FOREIGN KEY (game_id) REFERENCES Games(game_id),
    FOREIGN KEY (rating_type_id) REFERENCES Rating_Types(rating_type_id)
);