from tkinter import *


def go_to_settings(root):
    import settings_functions
    settings_functions.create_settings_menu(root)

def go_to_story_selection(root):
    import choose_story
    choose_story.create_story_menu(root)

def close_application(root):
    root.destroy()

def main_menu(root):
    global background_image1
    for widget in root.winfo_children():
        widget.destroy()
    root.title("Joep's Adventures in Wonderland")
    button_frame = Frame(root)
    button_frame.pack(side="right", padx=120, pady=20)

    button_start_game = Button(button_frame, text="Start Game", height=8, width=50, command=lambda: go_to_story_selection(root))
    button_settings_menu = Button(button_frame, text="Settings", height=8, width=50, command=lambda: go_to_settings(root))
    button_quit_game = Button(button_frame, text="Quit", height=8, width=50, command=lambda: close_application(root))

    background_image1 = PhotoImage(file="./Images/start_screen.jpg")
    background_image = Label(root, image=background_image1)
    background_image.pack(fill="both", expand=True)

    button_start_game.pack(pady=30)
    button_settings_menu.pack(pady=30)
    button_quit_game.pack(pady=30)

def main():
    root = Tk()
    root.state("zoomed")
    main_menu(root)
    root.mainloop()

if __name__ == "__main__":
    main()
