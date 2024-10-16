import tkinter as tk
from tkinter import ttk
from PIL import Image, ImageTk

def resize_image(event):
    window = event.widget.winfo_toplevel()

    new_width = window.winfo_width()
    new_height = window.winfo_height()

    if new_width == window.last_width and new_height == window.last_height:
        return

    window.last_width, window.last_height = new_width, new_height

    resized = window.original_image.resize((new_width, new_height), Image.Resampling.LANCZOS)
    new_image = ImageTk.PhotoImage(resized)

    window.background_image.config(image=new_image)
    window.background_image.image = new_image

def main():
    original_image = Image.open("./Images/start_screen.jpg")

    #Creeert het startscreen
    start_screen = tk.Tk()
    start_screen.title("Joep's adventures in wonderland")
    # creeeren van buttons
    button_start_game = tk.Button(start_screen, text="Start Game")
    button_settings_menu = tk.Button(start_screen, text="Settings")
    button_quit_game = tk.Button(start_screen, text="Quit")
    button_start_game.pack(side="right", padx=100)
    #background
    background_image = ttk.Label(start_screen)
    background_image.pack(fill="both", expand=True)
    #image rescaling
    start_screen.original_image = original_image
    start_screen.background_image = background_image
    start_screen.last_width = 0
    start_screen.last_height = 0
    start_screen.state("zoomed")
    start_screen.bind("<Configure>", resize_image)


    start_screen.mainloop()

if __name__ == "__main__":
    main()
