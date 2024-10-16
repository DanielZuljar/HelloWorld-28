from tkinter import *

def create_story_menu(root):
    for widget in root.winfo_children():
        widget.destroy()
