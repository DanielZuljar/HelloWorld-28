import tkinter as tk
from tkinter import ttk

def close_application(root):
    root.destroy()

def main():
    start_screen = tk.Tk()
    start_screen.title("Joep's Adventures in Wonderland")

    button_frame = ttk.Frame(start_screen)
    button_frame.pack(side="right", padx=120, pady=20)

    button_start_game = tk.Button(button_frame, text="Start Game", height=8, width=50)
    button_settings_menu = tk.Button(button_frame, text="Settings", height=8, width=50)
    button_quit_game = tk.Button(button_frame, text="Quit", height=8, width=50, command=lambda: close_application(start_screen))

    button_start_game.pack(pady=30)
    button_settings_menu.pack(pady=30)
    button_quit_game.pack(pady=30)

    background_image1 = tk.PhotoImage(file="./Images/start_screen.jpg")
    background_image = tk.Label(start_screen, image=background_image1)
    background_image.pack(fill="both", expand=True)

    start_screen.state("zoomed")

    start_screen.mainloop()

if __name__ == "__main__":
    main()
