from data import get_json_data
from tkinter import *


def update_settings_save(fontsize, volume):
    with open('../data_files/user_app_preferences.txt', 'w') as file:
        file.write(f'{fontsize}::{volume}')


def return_to_main_menu(root, fontsize, volume):
    from main import main_menu
    update_settings_save(fontsize, volume)
    main_menu(root, fontsize)


def check_password(input_password, error_label, root, fontsize, volume):
    correct_password = "wachtwoord"

    if input_password.get() == correct_password:
        error_label.config(text="Password correct! Access granted.", fg="green")
        chosen_story = "example_story"
        choices = check_ending_based_on_choices(chosen_story)
        print(choices)

    else:
        error_label.config(text="Incorrect password, please try again.", fg="red")


def create_admin_password_screen(root, fontsize, volume):
    for widget in root.winfo_children():
        widget.destroy()
    root.title("Admin settings")

    center_frame = Frame(root)
    center_frame.place(relx=0.5, rely=0.5, anchor=CENTER)

    enter_password_label = Label(center_frame, text="Enter password below", font=("Arial", fontsize))
    password_input = Entry(center_frame, show="*", font=("Arial", fontsize))

    error_label = Label(center_frame, text="", font=("Arial", fontsize))

    enter_password_label.pack(pady=10)
    password_input.pack(pady=10)
    error_label.pack(pady=10)

    submit_button = Button(center_frame, text="Submit", font=("Arial", fontsize),
                           command=lambda: check_password(password_input, error_label, root, fontsize, volume))
    submit_button.pack(pady=10)

    return_button = Button(root, text="Return to main menu", font=("Arial", fontsize),
                           command=lambda: return_to_main_menu(root, fontsize, volume))
    return_button.place(x=1, y=1)


def check_ending_based_on_choices(chosen_story):
    extracted_choices = []
    filename = "../data_files/data.json"
    story_data = get_json_data(filename)["story_data"][f"{chosen_story}"]["choices"]
    for choice in story_data:
        choice_info = {"id": choice["id"], "choices": {}}
        for option_key, option in choice["options"].items():
            choice_info["choices"][option_key] = option["decision_value"]
        extracted_choices.append(choice_info)
    return extracted_choices


def add_texts_to_story(story_id):
    pass


def add_new_story():
    pass


def main():
    print(check_ending_based_on_choices("story_1"))
