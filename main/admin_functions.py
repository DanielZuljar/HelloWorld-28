from data import get_json_data
from tkinter import *

def update_settings_save(fontsize, volume):
    with open('user_app_preferences.txt', 'w') as file:
        file.write(F'{fontsize}::{volume}')

def return_to_main_menu(root, fontsize, volume):
    from main import main_menu
    update_settings_save(fontsize, volume)
    main_menu(root, fontsize)

def create_admin_password_screen(root, fontsize, volume):
    for widget in root.winfo_children():
        widget.destroy()

    root.title("Enable admin settings")

    enter_password_label = Label(root, text="Enter password below.")
    password_input = Entry(root, show="*")
    return_button = Button(root, text="Return to main menu",font=("Arial", fontsize), command=lambda: return_to_main_menu(root, fontsize, volume))
    return_button.place(x=1, y=1)

    # if password_input == "wachtwoord":
    #

    enter_password_label.pack()
    password_input.pack()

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