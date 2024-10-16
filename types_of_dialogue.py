from tkinter import *

def no_choice():
    # create object
    root = Tk()
    root.title("game 2 choices")
    root.state('zoomed')

    # create Buttons
    next_promt = Button(root, text="Menu", padx=25, pady=10, bd=10)
    menu = Button(root, text="Menu", padx=25, pady=10, bd=10)

    # create label
    dialogue = Label(root, text="Dialogue", bg="red")
    your_character = Label(root, text="Your character", bg="red")

    # place Buttons
    next_promt.place(relx=0.9, rely=0.85)
    menu.place(relx=0.9, rely=0.075)

    # place labels
    your_character.place(relx=0.1, rely=0.075)
    dialogue.place(relx=0.4, rely=0.85)

    # Execute tkinter
    root.mainloop()

def two_choices():
    # create object
    root = Tk()
    root.title("game 2 choices")
    root.state('zoomed')

    # create Buttons
    choice_1 = Button(root, text = "Choice 1", padx = 150, pady = 250, bg = "blue")
    choice_2 = Button(root, text = "Choice 2", padx = 150, pady = 250, bg = "blue")
    menu = Button(root, text = "Menu", padx = 25, pady = 10, bd=10)

    # create label
    dialogue = Label(root, text = "Dialogue", bg = "red")
    your_character = Label(root, text = "Your character", bg = "red")

    # place Buttons
    choice_1.place(relx = 0.1, rely = 0.125)
    choice_2.place(relx=0.6, rely=0.125)
    menu.place(relx = 0.9, rely = 0.075)

    # place labels
    your_character.place(relx=0.1, rely=0.075)
    dialogue.place(relx = 0.4, rely = 0.85)

    # Execute tkinter
    root.mainloop()

def three_choices():
    # create object
    root = Tk()
    root.title("game 2 choices")
    root.state('zoomed')

    # create Buttons
    choice_1 = Button(root, text = "Choice 1", padx = 125, pady = 250, bg = "blue")
    choice_2 = Button(root, text = "Choice 2", padx = 125, pady = 250, bg = "blue")
    choice_3 = Button(root, text="Choice 2", padx=125, pady=250, bg="blue")
    menu = Button(root, text = "Menu", padx = 25, pady = 10, bd=10)

    # create label
    dialogue = Label(root, text = "Dialogue", bg = "red")
    your_character = Label(root, text = "Your character", bg = "red")

    # place Buttons
    choice_1.place(relx = 0.075, rely = 0.125)
    choice_2.place(relx = 0.675, rely = 0.125)
    choice_3.place(relx = 0.375, rely = 0.125)
    menu.place(relx = 0.9, rely = 0.075)

    # place labels
    your_character.place(relx=0.1, rely=0.075)
    dialogue.place(relx = 0.4, rely = 0.85)

    # Execute tkinter
    root.mainloop()