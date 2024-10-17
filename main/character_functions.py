from pyglet import image

from data import get_json_data
from tkinter import *
from main import main_menu
from PIL import Image, ImageTk


def return_to_main_menu(root, fontsize):
    main_menu(root, fontsize)

def create_choose_character_screen(root, fontsize, story_id):
    for widget in root.winfo_children():
        widget.destroy()

    root.title("Choose Character")
    choose_character_label = Label(text="Choose your character!")
    choose_character_label.pack(pady=10)

    # Frodo
    frodo_image = Image.open('./images/frodo_baggings_profile.png')
    frodo_image_resized = frodo_image.resize((230, 230))
    frodo_image_clickable = ImageTk.PhotoImage(frodo_image_resized)
    frodo_image_frame = Frame(root)  # Create a frame for Frodo's button and label
    frodo_image_frame.pack(side=LEFT, padx=20, pady=20)
    button_frodo = Button(frodo_image_frame, image=frodo_image_clickable, command=lambda: choose_character(root, story_id, "frodo"))
    button_frodo.pack(pady=10)
    label_frodo = Label(frodo_image_frame, text="Frodo", font=("Arial", fontsize))
    label_frodo.pack()

    # Gandalf
    gandalf_image = Image.open('./images/gandalf_gray_profile.png')
    gandalf_image_resized = gandalf_image.resize((230, 230))
    gandalf_image_clickable = ImageTk.PhotoImage(gandalf_image_resized)
    gandalf_image_frame = Frame(root)  # Create a frame for Gandalf's button and label
    gandalf_image_frame.pack(side=LEFT, padx=20, pady=20)
    button_gandalf = Button(gandalf_image_frame, image=gandalf_image_clickable, command=lambda: choose_character(root, story_id, "gandalf"))
    button_gandalf.pack(pady=10)
    label_gandalf = Label(gandalf_image_frame, text="Gandalf", font=("Arial", fontsize))
    label_gandalf.pack()

    # Smeagol
    smeagol_image = Image.open('./images/smeagol_profile.png')
    smeagol_image_resized = smeagol_image.resize((230, 230))
    smeagol_image_clickable = ImageTk.PhotoImage(smeagol_image_resized)
    smeagol_image_frame = Frame(root)  # Create a frame for Smeagol's button and label
    smeagol_image_frame.pack(side=LEFT, padx=20, pady=20)
    button_smeagol = Button(smeagol_image_frame, image=smeagol_image_clickable, command=lambda: choose_character(root, story_id, "smeagol"))
    button_smeagol.pack(pady=10)
    label_smeagol = Label(smeagol_image_frame, text="Smeagol", font=("Arial", fontsize))
    label_smeagol.pack()

    # Legolas
    legolas_image = Image.open('./images/legolas_profile.png')
    legolas_image_resized = legolas_image.resize((230, 230))
    legolas_image_clickable = ImageTk.PhotoImage(legolas_image_resized)
    legolas_image_frame = Frame(root)  # Create a frame for Legolas's button and label
    legolas_image_frame.pack(side=LEFT, padx=20, pady=20)
    button_legolas = Button(legolas_image_frame, image=legolas_image_clickable, command=lambda: choose_character(root, story_id, "legolas"))
    button_legolas.pack(pady=10)
    label_legolas = Label(legolas_image_frame, text="Legolas", font=("Arial", fontsize))
    label_legolas.pack()

    # Gimli
    gimli_image = Image.open('./images/gimli_profile.png')
    gimli_image_resized = gimli_image.resize((230, 230))
    gimli_image_clickable = ImageTk.PhotoImage(gimli_image_resized)
    gimli_image_frame = Frame(root)  # Create a frame for Gimli's button and label
    gimli_image_frame.pack(side=LEFT, padx=20, pady=20)
    button_gimli = Button(gimli_image_frame, image=gimli_image_clickable, command=lambda: choose_character(root, story_id, "gimli"))
    button_gimli.pack(pady=10)
    label_gimli = Label(gimli_image_frame, text="Gimli", font=("Arial", fontsize))
    label_gimli.pack()

    # Custom Character
    custom_char_image = Image.open('./images/custom_char.png')
    custom_char_image_resized = custom_char_image.resize((230, 230))
    custom_char_image_clickable = ImageTk.PhotoImage(custom_char_image_resized)
    custom_char_image_frame = Frame(root)  # Create a frame for custom character's button and label
    custom_char_image_frame.pack(side=LEFT, padx=20, pady=20)
    button_custom_character = Button(custom_char_image_frame, image=custom_char_image_clickable, command=lambda: make_new_character())
    button_custom_character.pack(pady=10)
    label_custom_character = Label(custom_char_image_frame, text="Create\ncustom character", font=("Arial", fontsize))
    label_custom_character.pack()

    # Return to main menu button
    return_button = Button(root, text="Return to main menu", font=("Arial", fontsize), command=lambda: return_to_main_menu(root, fontsize))
    return_button.place(x=1, y=1)

    # Keep references to the images
    frodo_image_frame.image = frodo_image_clickable
    gandalf_image_frame.image = gandalf_image_clickable
    smeagol_image_frame.image = smeagol_image_clickable
    legolas_image_frame.image = legolas_image_clickable
    gimli_image_frame.image = gimli_image_clickable
    custom_char_image_frame.image = custom_char_image_clickable


def choose_character(root, story_id, character):
    print(f"Character: {character} koos voor het verhaal: {story_id}")
    pass


def make_new_character():
    #user_choice, name, species, skill, icon
    pass
