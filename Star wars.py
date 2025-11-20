import json

with open("Star_wars.json", "r") as file:
    data = json.load(file)
    print(data)
    print(json.dumps(data, indent=4))

for item in data["results"]:
    print(item["name"]) 
    print(f"- {item["height"]}")
    print(f"- {item["mass"]}")
    print(f"- {item["hair_color"]}") 
    print(f"- {item["eye_color"]}") 
    print(f"- {item["birth_year"]}")
    print(f"- {item["gender"]}")
    print("\n")