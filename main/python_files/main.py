import os
from tkinter import *
from music import *
from PIL import Image, ImageTk


def go_to_settings(root, fontsize):
    import settings_functions
    settings_functions.create_settings_menu(root, fontsize)


def go_to_story_selection(root, fontsize):
    import choose_story
    choose_story.choose_story_menu(root, fontsize)


def close_application(root):
    global egg_background
    for widget in root.winfo_children():
        widget.destroy()
    root.title("Bye for now!")
    root.geometry("400x400")
    egg_background = ImageTk.PhotoImage(Image.open("../Images/bye.png"))
    labelimg = Label(root, image=egg_background)
    labelimg.pack()
    root.after(1500, root.destroy)

def resize_background(image_path, window_width, window_height):
    image = Image.open(image_path)
    img_width, img_height = image.size

    aspect_ratio = img_width / img_height
    if window_width / window_height > aspect_ratio:
        new_height = window_height
        new_width = int(new_height * aspect_ratio)
    else:
        new_width = window_width
        new_height = int(new_width / aspect_ratio)
    resized_image = image.resize((new_width, new_height), Image.LANCZOS)
    return ImageTk.PhotoImage(resized_image)


def user_app_preferences(filepath):
    with open(filepath, "r") as file:
        line = file.read().strip()
        font_size, sound = line.split('::')
        return int(font_size), int(sound)


def main_menu(root, fontsize):
    global background_image1
    for widget in root.winfo_children():
        widget.destroy()

    root.title("Joep's Adventures in Wonderland")

    window_width = root.winfo_screenwidth()
    window_height = root.winfo_screenheight()

    background_image1 = resize_background("../Images/lord_background.png", window_width, window_height)
    background_label = Label(root, image=background_image1)
    background_label.image = background_image1
    background_label.place(x=0, y=0, relwidth=1, relheight=1)

    button_frame = Frame(root, bg='#525d3c')
    button_frame.pack(side="right", padx=15)
    welcome_label = Label(button_frame, text="Welcome to Joep's Adventures!", font=('Arial', fontsize))
    welcome_label.pack(pady=10)

    button_start_game = Button(button_frame, text="Start Game", font=('Arial', fontsize), height=8, width=45, command=lambda: go_to_story_selection(root, fontsize))
    button_settings_menu = Button(button_frame, text="Settings", height=8, width=45, font=('Arial', fontsize), command=lambda: go_to_settings(root, fontsize))
    button_quit_game = Button(button_frame, text="Quit", height=8, width=45, font=('Arial', fontsize), command=lambda: close_application(root))

    button_start_game.pack(pady=10)
    button_settings_menu.pack(pady=10)
    button_quit_game.pack(pady=10)


def main():
    root = Tk()
    root.state("zoomed")
    font_size, sound_settings = user_app_preferences('../data_files/user_app_preferences.txt')
    main_menu(root, font_size)
    play_main_menu_music()
    root.mainloop()


if __name__ == "__main__":
    main()
