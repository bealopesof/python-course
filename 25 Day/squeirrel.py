import pandas as pd

data_central_park = pd.read_csv("park_squirrel.csv")


grey_squirrel_count = len(data_central_park[data_central_park["Primary Fur Color"] == "Gray"])
red_squirrel_count = len(data_central_park[data_central_park["Primary Fur Color"] == "Cinnamon"])
black_squirrel_count = len(data_central_park[data_central_park["Primary Fur Color"] == "Black"])



print(grey_squirrel_count)
print(red_squirrel_count)
print(black_squirrel_count)

data_dict = {
    "Fur Color": ["Gray", "Cinnamon", "Black"],
    "Count": [grey_squirrel_count, red_squirrel_count, black_squirrel_count]
}

pd.DataFrame(data_dict).to_csv("squirrel_count.csv", index=False)