from tkinter import *
from main import main_menu
from settings_functions import *

def go_to_pause_menu(root, fontsize, volume):
    #destroy former
    for widget in root.winfo_children():
        widget.destroy()

    #create buttons
    button_to_settings = Button(root, text="Settings", command = lambda : create_settings_menu(root, fontsize))
    button_to_main_menu = Button(root, text="Quit game", command=lambda: return_to_main_menu(root, fontsize, volume))
    button_back_to_game_button = Button(root, text="Settings", command = lambda : go_back_to_game(root))

    #place buttons
    button_to_settings.place(relx=0.4, rely=0.7)
    button_to_main_menu.place(relx=0.4, rely=0.8)
    button_back_to_game_button.place(relx=0.8, rely=0.3)



def return_to_main_menu(root, fontsize, volume):
    update_settings_save(fontsize, volume)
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