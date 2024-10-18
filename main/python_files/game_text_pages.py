
from tkinter import *
from PIL import Image, ImageTk
from save_file_function import *
from data import *
from battle_functions import *


story = ""
choice_value = 0


def add_back_to_main_menu_button(root, fontsize):
    from main import main_menu
    back_button_frame = Frame(root)
    back_button_frame.place(relx=0.95, rely=0.05, anchor='ne')

    back_button = Button(back_button_frame, text="Back to Main Menu", padx=10, pady=5, font=("Arial", fontsize),
                         command=lambda: main_menu(root, fontsize))
    back_button.pack()


def run_story(root, story_number, character, fontsize):
    admin = check_if_admin("../data_files/data.json")
    json_data = get_json_data("../data_files/data.json")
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

    data = get_json_data('data.json')
    character_dict = {}
    for i in data["characters"]:
        if i["name"] == character:
            character_dict = i
    add_back_to_main_menu_button(root, fontsize)
    progress_story(root, story_choices, starting_choice_index, story_number, character_dict, fontsize, admin)


def progress_story(root, story_choices, choice_index, story_number, character, fontsize, admin):
    if choice_index == len(story_choices) - 1:
        return

    choice_data = story_choices[choice_index]
    dialogue = replace_in_string(" \n".join(choice_data['dialogue']), character['name'])
    options = choice_data['options']
    num_choices = len(options)

    if num_choices == 2:
        two_choices(root, replace_in_string(options['option1']['text'], character['name']),
                    replace_in_string(options['option2']['text'], character['name']), dialogue, story_choices,
                    choice_index, story_number, character, fontsize, admin)
    elif num_choices == 3:
        three_choices(root, replace_in_string(options['option1']['text'], character['name']),
                      replace_in_string(options['option2']['text'], character['name']),
                      replace_in_string(options['option3']['text'], character['name']),
                      dialogue, story_choices, choice_index, story_number, character, fontsize, admin)


def create_dialogue_label(root, dialogue, fontsize):
    dialogue_frame = Frame(root, padx=10, pady=10)
    dialogue_frame.place(relx=0.5, rely=0.75, relwidth=0.7, anchor='n')

    dialogue_label = Label(dialogue_frame, text=dialogue, wraplength=2 * root.winfo_width(),
                           font=('Helvetica', fontsize), justify=LEFT)
    dialogue_label.pack(fill='both', expand=True)


def no_choice(root, response, story_choices, choice_index, story_number, character, fontsize, admin):
    for widget in root.winfo_children():
        widget.destroy()

    add_back_to_main_menu_button(root, fontsize)

    if choice_index < len(story_choices):
        button_frame = Frame(root)
        button_frame.place(relx=0.5, rely=0.15, anchor='n')
        next_button = Button(button_frame, text="Next", padx=50, pady=20,
                             command=lambda: progress_story(root, story_choices, choice_index, story_number, character,
                                                            fontsize, admin))
        next_button.pack()

    create_dialogue_label(root, response, fontsize)


def two_choices(root, choice1_text, choice2_text, dialogue, story_choices, choice_index, story_number, character,
                fontsize, admin):
    from main import resize_background
    for widget in root.winfo_children():
        widget.destroy()

    window_width = root.winfo_screenwidth()
    window_height = root.winfo_screenheight()
    background_image_during_story = resize_background('../Images/eye_wallpaper_choice_storys.png', window_width, window_height)
    story_background_image_blur = Label(root, image=background_image_during_story)
    story_background_image_blur.image = background_image_during_story
    story_background_image_blur.place(x=0, y=0, relwidth=1, relheight=1)

    add_back_to_main_menu_button(root, fontsize)

    choice_frame = Frame(root)
    choice_frame.place(relx=0.5, rely=0.15, anchor='n')

    options = story_choices[choice_index]['options']

    choice1_image_path = options['option1'].get('image', None)
    choice2_image_path = options['option2'].get('image', None)

    if choice1_image_path:
        choice1_image = ImageTk.PhotoImage(Image.open(choice1_image_path).resize((400, 400)))
    else:
        choice1_image = None

    if choice2_image_path:
        choice2_image = ImageTk.PhotoImage(Image.open(choice2_image_path).resize((400, 400)))
    else:
        choice2_image = None

    choice_1_btn = Button(choice_frame, text=choice1_text, padx=150, pady=50, image=choice1_image,
                          compound='center',
                          bg='green' if options['option1']['decision_value'] > 0 and admin == True else 'SystemButtonFace',
                          command=lambda: handle_choice(root, story_choices, choice_index + 1, 'option1', story_number,
                                                        character, fontsize, admin))
    choice_1_btn.image = choice1_image

    choice_2_btn = Button(choice_frame, text=choice2_text, padx=150, pady=50, image=choice2_image,
                          compound='center',
                          bg='green' if options['option2']['decision_value'] > 0 and admin == True else 'SystemButtonFace',
                          command=lambda: handle_choice(root, story_choices, choice_index + 1, 'option2', story_number,
                                                        character, fontsize, admin))
    choice_2_btn.image = choice2_image

    choice_1_btn.pack(side=LEFT, padx=10)
    choice_2_btn.pack(side=LEFT, padx=10)

    create_dialogue_label(root, dialogue, fontsize)


def three_choices(root, choice1_text, choice2_text, choice3_text, dialogue, story_choices, choice_index, story_number,
                  character, fontsize, admin):
    from main import resize_background
    for widget in root.winfo_children():
        widget.destroy()

    window_width = root.winfo_screenwidth()
    window_height = root.winfo_screenheight()
    background_image_during_story = resize_background('../Images/eye_wallpaper_choice_storys.png', window_width,
                                                      window_height)
    story_background_image_blur = Label(root, image=background_image_during_story)
    story_background_image_blur.image = background_image_during_story
    story_background_image_blur.place(x=0, y=0, relwidth=1, relheight=1)

    add_back_to_main_menu_button(root, fontsize)

    choice_frame = Frame(root)
    choice_frame.place(relx=0.5, rely=0.15, anchor='n')

    options = story_choices[choice_index]['options']
    choice_1_btn = Button(choice_frame, text=choice1_text, padx=125, pady=50,
                          bg='green' if options['option1']['decision_value'] > 0 and admin == True else 'SystemButtonFace',
                          command=lambda: handle_choice(root, story_choices, choice_index + 1, 'option1', story_number,
                                                        character, fontsize, admin))
    choice_2_btn = Button(choice_frame, text=choice2_text, padx=125, pady=50,
                          bg='green' if options['option2']['decision_value'] > 0 and admin == True else 'SystemButtonFace',
                          command=lambda: handle_choice(root, story_choices, choice_index + 1, 'option2', story_number,
                                                        character, fontsize, admin))
    choice_3_btn = Button(choice_frame, text=choice3_text, padx=125, pady=50,
                          bg='green' if options['option3']['decision_value'] > 0 and admin == True else 'SystemButtonFace',
                          command=lambda: handle_choice(root, story_choices, choice_index + 1, 'option3', story_number,
                                                        character, fontsize, admin))

    choice_1_btn.pack(side=LEFT, padx=10)
    choice_2_btn.pack(side=LEFT, padx=10)
    choice_3_btn.pack(side=LEFT, padx=10)

    create_dialogue_label(root, dialogue, fontsize)


def handle_choice(root, story_choices, choice_index, selected_option_key, story_number, character, fontsize, admin):
    from end_screen import story_won
    from end_screen import story_lost
    options = story_choices[choice_index]['options']
    selected_option = options[selected_option_key]
    enemy = []

    if selected_option['battle']:
        enemy = selected_option['enemies']

    saved_data = load(character, story_number)

    if saved_data is None:
        saved_data = {"choice_value": 0}

    current_choice_value = saved_data.get("choice_value", 0)
    updated_choice_value = current_choice_value + selected_option['decision_value']

    new_save_data = {
        "character": character,
        "current_story": story_number,
        "choice_moment_id": choice_index,
        "choice_value": updated_choice_value
    }
    print(updated_choice_value)

    if choice_index == 7:  # This means it's the last choice
        if updated_choice_value > 0:

            no_choice(root, options['option1']['response'], story_choices, choice_index, story_number, character,
                      fontsize, admin)
            root.after(1000, lambda: story_won(root, fontsize))
        else:

            no_choice(root, options['option2']['response'], story_choices, choice_index, story_number, character,
                      fontsize, admin)
            root.after(1000, lambda: story_lost(root, fontsize))

        new_save_data = {
            "character": [],
            "current_story": story_number,
            "choice_moment_id": 0,
            "choice_value": 0
        }

    update_save_file(new_save_data)
    if selected_option['battle']:
        if fight_enemy(character, enemy[0]):
            no_choice(root, selected_option['response'][0], story_choices, choice_index, story_number, character,
                      fontsize, admin)
        else:
            no_choice(root, f"You fought bravely, but you were unfortunately killed by the {enemy[0]}", story_choices,
                      choice_index, story_number, character, fontsize, admin)
        progress_story(root, story_choices, choice_index, story_number, character, fontsize, admin)
    elif selected_option['response']:
        no_choice(root, selected_option['response'][0], story_choices, choice_index, story_number, character, fontsize, admin)
    else:
        progress_story(root, story_choices, choice_index, story_number, character, fontsize, admin)
