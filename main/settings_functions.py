import tkinter as tk
from tkinter import ttk


class SettingsMenu:
    def __init__(self, root):
        self.root = root
        self.root.title("Settings Menu")

        # Volume Label and Slider
        self.volume_label = ttk.Label(root, text="Volume")
        self.volume_label.pack(pady=10)

        self.volume_value_label = ttk.Label(root, text="Volume: 50")
        self.volume_value_label.pack(pady=5)

        self.volume_slider = ttk.Scale(root, from_=0, to=100, orient='horizontal', command=self.update_volume)
        self.volume_slider.set(50)  # Default volume
        self.volume_slider.pack(pady=10)

        # Font Size Label and Slider
        self.font_label = ttk.Label(root, text="Font Size")
        self.font_label.pack(pady=10)

        self.font_slider = ttk.Scale(root, from_=8, to=30, orient='horizontal', command=self.update_font_size)
        self.font_slider.set(12)  # Default font size
        self.font_slider.pack(pady=10)

        # Sample Text to Show Font Size Change
        self.sample_text = ttk.Label(root, text="This is the current font size", font=("Arial", 12))
        self.sample_text.pack(pady=20)

    def update_volume(self, volume):
        volume_value = int(float(volume))
        self.volume_value_label.config(text=f"Volume: {volume_value}")
        print(f"Volume set to: {volume_value}")

    def update_font_size(self, font_size):
        font_size_value = int(float(font_size))
        if hasattr(self, 'sample_text'):
            self.sample_text.config(font=("Arial", font_size_value))
            print(f"Font size set to: {font_size_value}")


if __name__ == "__main__":
    root = tk.Tk()
    app = SettingsMenu(root)
    root.mainloop()
