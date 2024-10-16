import json
import os
from data import get_json_data

save_file = 'user.json'
data_file = 'data.json'

selected_character = get_json_data('data.json')['characters'][0]

# variabele naam heeft een typefout
story_numberr = 'story_3'


# Load moet aangeroepen worden wanneer en verhaal gestart worden
def load(character, story_number):
    if os.path.isfile(save_file):
        with open(save_file, 'r') as file:
            save_data = json.load(file)

        if "saves" in save_data and isinstance(save_data["saves"], list):
            for save in save_data["saves"]:
                if save.get("current_story") == story_number and save.get("character"):
                    print(
                        f"Save found for story {story_number} with character: {save['character']}. Continuing with save.")
                    return

            print(f"No valid save for story {story_number}. Starting new save.")
            start_new_save(character, story_number)
        else:

            print("No valid 'saves' key. Starting new save.")
            start_new_save(character, story_number)
    else:
        print("No save file found. Starting new save.")
        start_new_save(character, story_number)


def start_new_save(character, story_number):
    data = get_json_data('data.json')
    # deze format wordt gebruikt voor saves, Character is altijd een dict
    new_save_data = {
        "character": selected_character,
        "inventory": [],
        "current_story": story_number,
        "choice_moment_id": 1,
        "choice_value": 0
    }

    update_save_file(new_save_data)


# gebruik deze bij elke stap om save te update, geef een dict met format zoals in comment boven deze beschreven
def update_save_file(new_save_data):
    if os.path.isfile(save_file):
        with open(save_file, 'r') as file:
            save_data = json.load(file)
    else:
        save_data = {"saves": []}

    if "saves" not in save_data:
        save_data["saves"] = []

    story_found = False
    for i, save in enumerate(save_data["saves"]):
        if save["current_story"] == new_save_data["current_story"]:
            save_data["saves"][i] = new_save_data
            story_found = True
            print(f"Updated save for {new_save_data['current_story']}")
            break

    if not story_found:
        save_data["saves"].append(new_save_data)
        print(f"Created new save for {new_save_data['current_story']}")

    with open(save_file, 'w') as file:
        json.dump(save_data, file, indent=4)


load(selected_character, story_numberr)
