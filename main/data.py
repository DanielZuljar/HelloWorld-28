import json


def get_json_data():
    with open('data.json', 'r') as file:
        json_data = json.load(file)

    return json_data
