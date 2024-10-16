from tkinter import *
from main import main_menu

volume_value_label = None
sample_text = None

#Update volume en update font size werken niet door nieuwe functie
def update_volume(volume):
    volume_value = int(float(volume))
    volume_value_label.config(text=f"Volume: {volume_value}")
    print(f"Volume set to: {volume_value}")


def update_font_size(font_size):
    font_size_value = int(float(font_size))
    sample_text.config(font=("Arial", font_size_value))
    print(f"Font size set to: {font_size_value}")


def return_to_main_menu(root):
    main_menu(root)

def create_settings_menu(root):
    global volume_value_label, sample_text
    for widget in root.winfo_children():
        widget.destroy()
    root.title("Settings Menu")
    volume_value_label = Label(root, text="Volume: 50")
    volume_value_label.pack(pady=5)

    volume_slider = Scale(root, from_=0, to=100, orient='horizontal', command=update_volume)
    volume_slider.set(50)
    volume_slider.pack(pady=10)

    font_label = Label(root, text="Font Size")
    font_label.pack(pady=10)

    font_slider = Scale(root, from_=8, to=30, orient='horizontal', command=update_font_size)
    font_slider.set(12)
    font_slider.pack(pady=10)

    sample_text = Label(root, text="This is the current font size.", font=("Arial", 12))
    sample_text.pack(pady=20)

    return_button = Button(root, text="Return to main menu", command=lambda : return_to_main_menu(root))
    return_button.place(x=0, y=0)
