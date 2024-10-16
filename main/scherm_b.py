from tkinter import Label


def maak_scherm_b_aan(venster):
    for widget in venster.winfo_children():
        widget.destroy()

    label = Label(venster, text="Dit is scherm B")
    label.pack()
