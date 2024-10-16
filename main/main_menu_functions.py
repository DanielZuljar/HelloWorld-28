from tkinter import Tk, Label, Button

def settings_screen():
    root = Tk()
    root.title = "Settings"
    root.geometry("1000x600")



    root.mainloop()

def warning():
    root = Tk()
    root.title("WARNING")
    root.geometry("200x200")
    warning_label = Label(root, text="Are you sure you want to return to the main menu?")
    confirm_button = Button(root, text="OK", command=root.destroy)
    cancel_button = Button(root, text="Cancel", command=root.destroy)

    warning_label.pack()
    confirm_button.pack()
    cancel_button.pack()

    root.mainloop()  #NOG NIET AF!!!