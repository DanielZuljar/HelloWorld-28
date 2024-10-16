import tkinter as tk
from tkinter import ttk

root = tk.Tk()
root.geometry("800x600")
root.title("Settings Menu")

def update_volume(volume):
    volume_value = int(float(volume))
    volume_value_label.config(text=f"Volume: {volume_value}")
    print(f"Volume set to: {volume_value}")


def update_font_size(font_size):
    font_size_value = int(float(font_size))
    sample_text.config(font=("Arial", font_size_value))
    print(f"Font size set to: {font_size_value}")


def return_to_main_menu():
    print("Returning to main menu.")
    root.destroy()

volume_value_label = ttk.Label(root, text="Volume: 50")
volume_value_label.pack(pady=5)

volume_slider = ttk.Scale(root, from_=0, to=100, orient='horizontal', command=update_volume)
volume_slider.set(50)
volume_slider.pack(pady=10)

font_label = ttk.Label(root, text="Font Size")
font_label.pack(pady=10)

font_slider = ttk.Scale(root, from_=8, to=30, orient='horizontal', command=update_font_size)
font_slider.set(12)
font_slider.pack(pady=10)

sample_text = ttk.Label(root, text="This is the current font size.", font=("Arial", 12))
sample_text.pack(pady=20)

return_button = ttk.Button(root, text="Return to main menu", command=return_to_main_menu)
return_button.place(x=0, y=0)

root.state("zoomed")
root.mainloop()
