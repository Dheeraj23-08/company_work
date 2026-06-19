import csv
with open("movies.csv", "r") as file:
    reader = csv.reader(file)
    for row in reader:
        print(row)

import json
with open("data.json", "r") as file:
    data = json.load(file)
    print(data)

#for data analysis use the pandas
import pandas as pd
data = pd.read_json("file.json")

import pandas as pd
data = pd.read_csv("file.csv")