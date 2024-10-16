from tkinter import *
from music import *

def placeholder():
    pass

def go_to_settings(root, fontsize):
    import settings_functions
    settings_functions.create_settings_menu(root, fontsize)

def go_to_story_selection(root, fontsize):
    import choose_story
    choose_story.choose_story_menu(root, fontsize)

def close_application(root, fontsize,):
    with open('user_app_preferences.txt', 'w') as file:
        file.write(F'{fontsize}::50') #basevolume van 50 aangezien we er nog niet aan zijn begonnen
    root.destroy()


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

    button_frame = Frame(root)
    button_frame.pack(side="right", padx=10, pady=20)

    button_start_game = Button(button_frame, text="Start Game", height=8, width=50, font=('Arial', fontsize), command=lambda: go_to_story_selection(root, fontsize))
    button_settings_menu = Button(button_frame, text="Settings", height=8, width=50, font=('Arial', fontsize), command=lambda: go_to_settings(root, fontsize))
    button_quit_game = Button(button_frame, text="Quit", height=8, width=50, font=('Arial', fontsize), command=lambda: close_application(root, fontsize))

    background_image1 = PhotoImage(file="./Images/start_screen.jpg")
    background_image = Label(root, image=background_image1)
    background_image.image = background_image1
    background_image.pack(fill="both", expand=True)

    button_start_game.pack(pady=20)
    button_settings_menu.pack(pady=20)
    button_quit_game.pack(pady=20)

    welcome_label = Label(root, text="Welcome to Joep's Adventures!", font=('Arial', fontsize))
    welcome_label.pack(pady=20)


def main():
    root = Tk()
    root.state("zoomed")

    font_size, sound_settings = user_app_preferences('user_app_preferences.txt')

    main_menu(root, font_size)
    play_main_menu_music()
    root.mainloop()



if __name__ == "__main__":
    main()
