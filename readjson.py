import json
with open("data.json", "r") as file:
    config = json.load(file)
    print(config)
