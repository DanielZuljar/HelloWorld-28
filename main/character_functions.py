from data import get_json_data
from tkinter import *
from main import main_menu

def return_to_main_menu(root, fontsize):
    main_menu(root, fontsize)

def create_choose_character_screen(root):
    for widget in root.winfo_children():
        widget.destroy()

    root.title("Choose Character")
    choose_character_label = Label(text="Choose your character!")
    button_frodo = Button(root, text="Frodo Baggings")
    button_gandalf = Button(root, text="Gandalf the Grey")
    button_smeagol = Button(root, text="Smeagol")
    button_legolas = Button(root, text="Legolas")
    button_gimli = Button(root, text="Gimli")
    button_custom_character = Button(root, text="Create custom character")

    choose_character_label.pack()
    button_frodo.pack()
    button_gandalf.pack()
    button_smeagol.pack()
    button_legolas.pack()
    button_gimli.pack()
    button_custom_character.pack()

    return_button = Button(root, text="Return to main menu", command=lambda: return_to_main_menu(root, fontsize)) #return knop werkt nog niet, moet nog gefixt worden.
    return_button.place(x=0, y=0)

def choose_character():
    pass




def make_new_character(user_choice, name, species, skill, icon):
    pass
