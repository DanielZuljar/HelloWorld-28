from data import *


def run_story1():
    json_data = get_json_data("data.json")
    story_data = json_data['story_data']['story_1']
    story_choices = story_data['choices']

    for i in range(len(story_choices)):
        for dialogue in story_choices[i]['dialogue']:
            print(replace_in_string(dialogue, "John Doe"))

        options = story_choices[i]["options"]

        print(f"option 1: {options['option1']['text']}")
        print(f"option 2: {options['option2']['text']}")

        if len(options) == 3:
            print(f"option 3: {options['option3']['text']}")

        choice = input("Make your choice: ")

        if options[f'option{choice}']['battle']:
            print()
            # Do battle thingy

        elif options[f'option{choice}']['response']:
            for responses in options[f'option{choice}']['response']:
                print(responses)


run_story1()

json_data = get_json_data()
weapons = json_data['weapons']
characters = json_data['characters']
test_character = characters[0]

def battle_system(character):
    pass