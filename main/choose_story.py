from tkinter import *
from PIL import Image, ImageTk

from character_functions import create_choose_character_screen

def return_to_main_menu(root, fontsize):
    from main import main_menu
    main_menu(root, fontsize)

story_ids = {
    'story_1': 'Adventure through Rivendell',
    'story_2': 'Adventure through Mirkwood',
    'story_3': 'Adventure through Fangorn Forest'
}

def open_new_page(root, story_id, fontsize):
    for widget in root.winfo_children():
        widget.destroy()

    new_label = Label(root, text=f"Your current selected story is... {story_ids[story_id]}", font=('Arial', fontsize))
    new_label.pack(pady=150)

    continue_button = Button(root, text="Continue", command=lambda: create_choose_character_screen(root, fontsize, story_id), font=('Arial', fontsize))
    continue_button.pack(pady=10)

    back_button = Button(root, text="Back To All stories", command=lambda: choose_story_menu(root, fontsize), font=('Arial', fontsize))
    back_button.pack(pady=10)

    return_button = Button(root, text="Return to main menu", font=("Arial", fontsize), command=lambda: return_to_main_menu(root, fontsize))
    return_button.place(x=1, y=1)

def choose_story_menu(root, fontsize):
    for widget in root.winfo_children():
        widget.destroy()

    main_label = Label(root, text="Choose your adventure!", font=('Arial', fontsize))
    main_label.pack(pady=150)

    container_frame = Frame(root)
    container_frame.pack(expand=True, fill='both')

    main_frame = Frame(container_frame)
    main_frame.pack(anchor=CENTER)

    story_1_image = Image.open("./Images/Rivendell_-_The_Hobbit.PNG")
    story_1_resized_image = story_1_image.resize((480, 196))
    story_1_clickable_to_progress_picture = ImageTk.PhotoImage(story_1_resized_image)
    story_1_frame = Frame(main_frame)

    story_1_text = Label(story_1_frame, text="Adventure through Rivendell", font=('Arial', fontsize))
    story_1_text.pack(side=TOP)

    button_story_1_pressable = Button(story_1_frame, image=story_1_clickable_to_progress_picture, command=lambda: open_new_page(root, 'story_1', fontsize))
    button_story_1_pressable.pack(side=TOP)
    story_1_frame.pack(side=LEFT)
    story_1_frame.image = story_1_clickable_to_progress_picture

    story_2_image = Image.open("./Images/lord+of+the+rings+places+mirkwood.png")
    story_2_resized_image = story_2_image.resize((480, 196))
    story_2_clickable_to_progress_picture = ImageTk.PhotoImage(story_2_resized_image)
    story_2_frame = Frame(main_frame)

    story_2_text = Label(story_2_frame, text="Adventure through Mirkwood", font=('Arial', fontsize))
    story_2_text.pack(side=TOP)

    button_story_2_pressable = Button(story_2_frame, image=story_2_clickable_to_progress_picture, command=lambda: open_new_page(root, 'story_2', fontsize))
    button_story_2_pressable.pack(side=TOP)
    story_2_frame.pack(side=LEFT)
    story_2_frame.image = story_2_clickable_to_progress_picture

    story_3_image = Image.open("./Images/TTTFangornForest.png")
    story_3_resized_image = story_3_image.resize((480, 196))
    story_3_clickable_to_progress_picture = ImageTk.PhotoImage(story_3_resized_image)
    story_3_frame = Frame(main_frame)

    story_3_text = Label(story_3_frame, text="Adventure through Fangorn Forest", font=('Arial', fontsize))
    story_3_text.pack(side=TOP)

    button_story_3_pressable = Button(story_3_frame, image=story_3_clickable_to_progress_picture,command=lambda: open_new_page(root, 'story_3', fontsize))
    button_story_3_pressable.pack(side=TOP)
    story_3_frame.pack(side=LEFT)
    story_3_frame.image = story_3_clickable_to_progress_picture

    return_button = Button(root, text="Return to main menu", font=("Arial", fontsize), command=lambda: return_to_main_menu(root, fontsize))
    return_button.place(x=1, y=1)
