import json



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
