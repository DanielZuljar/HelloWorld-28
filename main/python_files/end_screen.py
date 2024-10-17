from tkinter import *
from main import main_menu
from PIL import Image, ImageTk


def story_won(root, fontsize):
    from main import resize_background
    for widget in root.winfo_children():
        widget.destroy()

    window_width = root.winfo_screenwidth()
    window_height = root.winfo_screenheight()
    vicory_background_image1 = resize_background("../Images/victory.png", window_width, window_height)
    victory_background_label = Label(root, image=vicory_background_image1)
    victory_background_label.image = vicory_background_image1
    victory_background_label.place(x=0, y=0, relwidth=1, relheight=1)
    from main import main_menu
    back_button_frame = Frame(root)
    back_button_frame.place(relx=0.95, rely=0.05, anchor='ne')

    back_button = Button(back_button_frame, text="Back to Main Menu", padx=10, pady=5,
                         command=lambda: main_menu(root, fontsize))
    back_button.pack()


def story_lost(root, fontsize):
    from main import resize_background
    for widget in root.winfo_children():
        widget.destroy()

    window_width = root.winfo_screenwidth()
    window_height = root.winfo_screenheight()
    lost_background_image1 = resize_background("../Images/you_lost.png", window_width, window_height)
    lost_background_label = Label(root, image=lost_background_image1)
    lost_background_label.image = lost_background_image1
    lost_background_label.place(x=0, y=0, relwidth=1, relheight=1)
    from main import main_menu
    back_button_frame = Frame(root)
    back_button_frame.place(relx=0.95, rely=0.05, anchor='ne')

    back_button = Button(back_button_frame, text="Back to Main Menu", padx=10, pady=5,
                         command=lambda: main_menu(root, fontsize))
    back_button.pack()
