from data import get_json_data


def check_ending_based_on_choices(chosen_story):
    extracted_choices = []
    filename = "data.json"
    story_data = get_json_data(filename)["story_data"][f"{chosen_story}"]["choices"]
    for choice in story_data:
        choice_info = {"id": choice["id"], "choices": {}}
        for option_key, option in choice["options"].items():
            choice_info["choices"][option_key] = option["decision_value"]
        extracted_choices.append(choice_info)
    return extracted_choices

def is_admin(hashed_password):
    pass

def add_texts_to_story(story_id):
    pass

def add_new_story():
    pass

def main():
    print(check_ending_based_on_choices("story_1"))

if __name__ == '__main__':
    main()