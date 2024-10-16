from tkinter import *
from main import main_menu

def go_to_pause_menu(root):
    #destroy former
    for widget in root.winfo_children():
        widget.destroy()

    #create buttons
    button_to_settings = Button(root, text="Settings", command = lambda : go_to_menu_setting(root))
    #button_to_main_menu = Button(root, text="Quit game", command=lambda: go_to_menu_setting(root, fontsize))
    back_to_game_button = Button(root, text="Settings", command = lambda : go_back_to_game(root))

    #place buttons
    button_to_settings.place(relx=0.4, rely=0.7)
    #button_to_main_menu.place(relx=0.4, rely=0.8)

def go_to_menu_setting(root):
    for widget in root.winfo_children():
        widget.destroy()

    #function for sound

    #function for fontsize

    return_button = Button(root, text="Save and return to menu", command=lambda: go_to_pause_menu(root))
    return_button.place(x=0, y=0)

def return_to_main_menu(root, fontsize):
    main_menu(root, fontsize)

def go_back_to_game(root): # deze functie moet nog helemaal gemaakt worden
    print("moet nog komen")

def main():
    root = Tk()
    root.state("zoomed")

    go_to_pause_menu(root)

    root.mainloop()

if __name__ == '__main__':
    main()