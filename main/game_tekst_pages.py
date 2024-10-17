import json
from tkinter import *
from save_file_function import *
from data import *
from battle_functions import *

story = ""
choice_value = 0


#
def run_story(root, story_number, character):
    print(character)
    json_data = get_json_data("data.json")
    character_dict = {}
    for data in json_data['characters']:
        if character == data['name']:
            character_dict = data
    saved_data = load(character, story_number)
    if saved_data is None:
        saved_data = {}

    story_data = json_data['story_data'][story_number]
    story_choices = story_data['choices']

    starting_choice_index = saved_data.get("choice_moment_id", 0)
    print(starting_choice_index)
    print(saved_data)

    data = get_json_data('data.json')
    character_dict = {}
    for i in data["characters"]:
        if i["name"] == character:
            character_dict = i
    print(f"test: {character_dict}")
    progress_story(root, story_choices, starting_choice_index, story_number, character_dict)


def progress_story(root, story_choices, choice_index, story_number, character):
    if choice_index >= len(story_choices):
        return

    choice_data = story_choices[choice_index]
    dialogue = replace_in_string(" \n".join(choice_data['dialogue']), character['name'])  # Replace placeholder
    options = choice_data['options']
    num_choices = len(options)

    if num_choices == 2:
        two_choices(root, replace_in_string(options['option1']['text'], character['name']),
                    replace_in_string(options['option2']['text'], character['name']), dialogue, story_choices,
                    choice_index,
                    story_number, character)
    elif num_choices == 3:
        three_choices(root, replace_in_string(options['option1']['text'], character['name']),
                      replace_in_string(options['option2']['text'], character['name']),
                      replace_in_string(options['option3']['text'], character['name']),
                      dialogue, story_choices, choice_index, story_number, character)


def create_dialogue_label(root, dialogue):
    dialogue_frame = Frame(root, padx=10, pady=10)
    dialogue_frame.place(relx=0.5, rely=0.75, relwidth=0.7, anchor='n')

    dialogue_label = Label(dialogue_frame, text=dialogue, wraplength=2 * root.winfo_width(),
                           font=('Helvetica', 14), justify=LEFT)
    dialogue_label.pack(fill='both', expand=True)


def no_choice(root, response, story_choices, choice_index, story_number, character):
    for widget in root.winfo_children():
        widget.destroy()

    button_frame = Frame(root)
    button_frame.place(relx=0.5, rely=0.15, anchor='n')

    next_button = Button(button_frame, text="Next", padx=50, pady=20,
                         command=lambda: progress_story(root, story_choices, choice_index, story_number, character))

    next_button.pack()

    create_dialogue_label(root, response)


def two_choices(root, choice1_text, choice2_text, dialogue, story_choices, choice_index, story_number, character):
    for widget in root.winfo_children():
        widget.destroy()

    choice_frame = Frame(root)
    choice_frame.place(relx=0.5, rely=0.15, anchor='n')

    choice_1_btn = Button(choice_frame, text=choice1_text, padx=150, pady=50,
                          command=lambda: handle_choice(root, story_choices, choice_index + 1, 'option1', story_number,
                                                        character))
    choice_2_btn = Button(choice_frame, text=choice2_text, padx=150, pady=50,
                          command=lambda: handle_choice(root, story_choices, choice_index + 1, 'option2', story_number,
                                                        character))

    choice_1_btn.pack(side=LEFT, padx=10)
    choice_2_btn.pack(side=LEFT, padx=10)

    create_dialogue_label(root, dialogue)


def three_choices(root, choice1_text, choice2_text, choice3_text, dialogue, story_choices, choice_index, story_number,
                  character):
    for widget in root.winfo_children():
        widget.destroy()

    choice_frame = Frame(root)
    choice_frame.place(relx=0.5, rely=0.15, anchor='n')

    choice_1_btn = Button(choice_frame, text=choice1_text, padx=125, pady=50,
                          command=lambda: handle_choice(root, story_choices, choice_index + 1, 'option1', story_number,
                                                        character))
    choice_2_btn = Button(choice_frame, text=choice2_text, padx=125, pady=50, bg="blue",
                          command=lambda: handle_choice(root, story_choices, choice_index + 1, 'option2', story_number,
                                                        character))
    choice_3_btn = Button(choice_frame, text=choice3_text, padx=125, pady=50,
                          command=lambda: handle_choice(root, story_choices, choice_index + 1, 'option3', story_number,
                                                        character))

    choice_1_btn.pack(side=LEFT, padx=10)
    choice_2_btn.pack(side=LEFT, padx=10)
    choice_3_btn.pack(side=LEFT, padx=10)

    create_dialogue_label(root, dialogue)


def handle_choice(root, story_choices, choice_index, selected_option_key, story_number, character):
    options = story_choices[choice_index]['options']
    selected_option = options[selected_option_key]

    new_save_data = {
        "character": character,
        "inventory": [],
        "current_story": story_number,
        "choice_moment_id": choice_index,
        "choice_value": selected_option['decision_value']
    }
    update_save_file(new_save_data)
    if selected_option['response']:
        no_choice(root, selected_option['response'][0], story_choices, choice_index, story_number, character)
    elif selected_option['battle']:
        fight_enemy(character, enemy)

        progress_story(root, story_choices, choice_index, story_number, character)
    else:
        progress_story(root, story_choices, choice_index, story_number, character)
