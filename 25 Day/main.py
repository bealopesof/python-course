# ================================================================
# FORMAS DE LER UM CSV SEM PANDAS
# ================================================================

# Método 1: usando open() e lendo linha a linha
# with open("weather_data.csv", "r") as file:
#     weather_data = file.readlines()
# 
# for line in weather_data.split("\n"):
#     print(line)                  # imprime a linha completa
#     data_split = line.split(",") # separa por vírgula
#     print(data_split)
#     data = [item.strip() for item in data_split]  # remove espaços extras
#     print(data)

# Método 2: usando a biblioteca csv
# import csv
# 
# with open("weather_data.csv", "r") as file:
#     weather_data = csv.reader(file)
#     temperature = []
#     for row in weather_data:
#         if row[1] == "temp":          # pulando o cabeçalho
#             temperature.append(int(row[1]))
#     print(temperature)

# ================================================================
# LENDO CSV COM PANDAS
# ================================================================
import pandas as pd

# Lê o CSV e cria um DataFrame
data = pd.read_csv("weather_data.csv")

# Transformar em dicionário (não é muito usado, mas útil)
# data_dict = data.to_dict()
# print(data_dict)

# Transformar coluna 'temp' em lista
# temp_list = data["temp"].tolist()
# print(temp_list)

# Calcular média de temperatura
# media = data["temp"].mean()
# print(f"{media:.2f}°C") 

# Pegar maior temperatura
# maior_temp = data["temp"].max()
# print(f"{maior_temp:.2f}°C")

# ================================================================
# PEGAR DADOS POR COLUNA OU LINHA
# ================================================================
# Acessar uma coluna
# print(data["condition"])
# print(data.condition)  # forma alternativa

# Acessar uma linha (ex: Monday)
# print(data[data.day == "Monday"])

# Obter valor específico da segunda coluna da linha Monday
# monday = data[data.day == "Monday"]
# monday_temp = monday.temp[0]
# monday_temp_f = monday_temp * 9/5 + 32
# print(f"{monday_temp_f:.2f}°F")

# ================================================================
# CRIAR UM DATAFRAME DO ZERO E SALVAR EM CSV
# ================================================================
data_dict = {
    "students": ["John", "Jane", "Jim"],
    "scores": [85, 90, 78]
}

data_df = pd.DataFrame(data_dict)

# Salvar em CSV (sem índice)
data_df.to_csv("students_scores.csv", index=False)