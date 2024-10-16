from tkinter import Label, Button
from tkinter.font import Font

from PIL import Image, ImageTk

from scherm_b import maak_scherm_b_aan


def ga_naar_scherm_b(venster):
    maak_scherm_b_aan(venster)


def maak_scherm_a_aan(venster):
    for widget in venster.winfo_children():
        widget.destroy()

    original_image = Image.open("hello_world.png")
    resized_image = original_image.resize((200, 200), Image.LANCZOS)
    voorbeeld_image = ImageTk.PhotoImage(resized_image)

    label_image = Label(venster, image=voorbeeld_image)
    label_image.image = voorbeeld_image

    label_font = Font(family="Aniron",size=36,weight="bold")

    label = Label(venster, text="Dit is scherm A", font=label_font)
    button = Button(venster, text="Ga naar scherm B", command=lambda : ga_naar_scherm_b(venster))

    label_image.bind("<Button-1>", lambda click_event: ga_naar_scherm_b(venster))

    label_image.pack()
    label.pack()
    button.pack()