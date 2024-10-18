from data import update_is_admin, check_if_admin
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
        admin_settings_screen(root, fontsize, volume)
    else:
        error_label.config(text="Incorrect password, please try again.", fg="red")

def admin_settings_screen(root, fontsize, volume):
    global admin_enabled_text
    for widget in root.winfo_children():
        widget.destroy()
    center_frame = Frame(root)
    center_frame.place(relx=0.5, rely=0.5, anchor=CENTER)
    change_admin_mode = Label(center_frame, text="Change admin mode", font=("Arial", fontsize))
    change_admin_mode.pack()

    admin_mode_slider = Scale(center_frame, from_=0, to=1, orient=HORIZONTAL, command=update_admin)
    admin_enabled_text = Label(center_frame, text="", font=("Arial", fontsize))

    if bool(check_if_admin("../data_files/data.json")):
        value = 1
        admin_mode_slider.set(1)
    else:
        value = 0
    update_admin(value)
    admin_mode_slider.pack()
    admin_enabled_text.pack()

    admin_note = Label(center_frame, text="Note: This admin setting will automatically disable if you close the app", font=("Arial", fontsize), fg="red")
    admin_note.pack()
    return_button = Button(root, text="Return to main menu", font=("Arial", fontsize),
                           command=lambda: return_to_main_menu(root, fontsize, volume))
    return_button.place(x=1, y=1)


def update_admin(value):
    if int(value) == 1:
        admin_enabled_text.config(text="Admin mode is currently enabled.\nTry going into one of the stories.\n The option that leads to a good ending will be green\nThe option that leads to a bad ending is red",fg='green')
        update_is_admin("../data_files/data.json", True)
    if int(value) == 0:
        admin_enabled_text.config(text="Admin mode is disabled!", fg='red')
        update_is_admin("../data_files/data.json", False)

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

def add_texts_to_story(story_id):
    pass


def add_new_story():
    pass

