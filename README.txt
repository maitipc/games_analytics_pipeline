:: GAMES ANALYTICS PIPELINE ::

O objetivo deste projeto é construir uma pipeline de dados que irá extrair algumas métricas sobre Games, usando a API RAWG.io.

A ideia é começar de forma simples e ir evoluindo em etapas.
As etapas foram definidas da seguinte forma:

1. Criação de uma pipeline batch simples, extraindo os dados da API, limpando com pandas e salvando os dados tratados no formato Parquet.
https://medium.com/@maitipcrucelli/construindo-uma-pipeline-de-dados-para-games-do-batch-ao-streaming-parte-1-7a997af47855

2. Fazer a modelagem dos dados, criando os modelos conceitual, lógico e físico. E então, criar o banco de dados. Usarei o SQLite.

3. Adicionar um pouco de complexidade, utilizando Spark para transformar esses dados.

4. Adicionar uma versão alternativa usando Apache Kafka, para processar os dados em streaming, com um producer que simula dados chegando e um consumer processando esses dados.

5. Levar essa pipeline Spark para o Databricks, criando notebook, cluster e usando o spark lá dentro.