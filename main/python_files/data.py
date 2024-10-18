import json
from xmlrpc.client import boolean, Boolean


def get_json_data(file_name):
    with open(f"../data_files/{file_name}", 'r') as file:
        json_data = json.load(file)

    return json_data


def replace_in_string(string, replacement):
    new_string = ""
    if "{selected character}" in string:
        new_string = string.replace("{selected character}", replacement)

    elif "{item}" in string:
        new_string = string.replace("{item}", replacement)
    else:
        new_string = string

    return new_string


def write_json_data(file_name, data):
    with open(file_name, 'w') as file:
        json.dump(data, file, indent=4)


def add_character_to_json(file_name, new_character):
    data = get_json_data(file_name)

    data['characters'].append(new_character)

    write_json_data(file_name, data)


def update_is_admin(file_name, value):
    with open(file_name, "r+") as file:
        data = json.load(file)
        if "is_admin" in data:
            data['is_admin'] = bool(value)
        file.seek(0)
        json.dump(data, file, indent=4)
        file.truncate()

def check_if_admin(file_name):
    with open(file_name, "r+") as file:
        data = json.load(file)
        if "is_admin" in data:
            return bool(data["is_admin"])

