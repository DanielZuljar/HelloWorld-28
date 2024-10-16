from tkinter import *
from data import *

def no_choice(root):
    for widget in root.winfo_children():
        widget.destroy()
    next_prompt = Button(root, text="Next", padx=25, pady=10, bd=10)
    menu = Button(root, text="Menu", padx=25, pady=10, bd=10)
    dialogue = Label(root, text="Dialogue", bg="red")
    your_character = Label(root, text="Your character", bg="red")
    next_prompt.place(relx=0.9, rely=0.85)
    menu.place(relx=0.9, rely=0.075)
    your_character.place(relx=0.1, rely=0.075)
    dialogue.place(relx=0.4, rely=0.85)

def two_choices(root, choice1, choice2):
    for widget in root.winfo_children():
        widget.destroy()
    choice_1 = Button(root, text = "Choice 1", padx = 150, pady = 250, bg = "blue")
    choice_2 = Button(root, text = "Choice 2", padx = 150, pady = 250, bg = "blue")
    menu = Button(root, text = "Menu", padx = 25, pady = 10, bd=10)
    dialogue = Label(root, text = "Dialogue", bg = "red")
    your_character = Label(root, text = "Your character", bg = "red")
    choice_1.place(relx = 0.1, rely = 0.125)
    choice_2.place(relx=0.6, rely=0.125)
    menu.place(relx = 0.9, rely = 0.075)
    your_character.place(relx=0.1, rely=0.075)
    dialogue.place(relx = 0.4, rely = 0.85)
    show_response(root)

def three_choices(root, choice_1, choice_2, choice_3):
    for widget in root.winfo_children():
        widget.destroy()
    choice_1 = Button(root, text = "Choice 1", padx = 125, pady = 250, bg = "blue")
    choice_2 = Button(root, text = "Choice 2", padx = 125, pady = 250, bg = "blue")
    choice_3 = Button(root, text="Choice 2", padx=125, pady=250, bg="blue")
    menu = Button(root, text = "Menu", padx = 25, pady = 10, bd=10)
    dialogue = Label(root, text = "Dialogue", bg = "red")
    your_character = Label(root, text = "Your character", bg = "red")
    choice_1.place(relx = 0.075, rely = 0.125)
    choice_2.place(relx = 0.675, rely = 0.125)
    choice_3.place(relx = 0.375, rely = 0.125)
    menu.place(relx = 0.9, rely = 0.075)
    your_character.place(relx=0.1, rely=0.075)
    dialogue.place(relx = 0.4, rely = 0.85)
    show_response(root)

def story_next_moment(root):
    #logica voor save files (heeft voorrang)
    json_data = get_json_data("data.json")
    story_data = json_data['story_data']['story_1']
    story_choices = story_data['choices']
    dialogue_list = []
    for i in range(len(story_choices)):
        for dialogue in story_choices[i]['dialogue']:
            dialogue_list.append(replace_in_string(dialogue, "John Doe")) #Character goes here
        options = story_choices[i]["options"]
        if len(options) == 3:
            three_choices(root, replace_in_string(options['option1']['text'],"John Doe"), replace_in_string(options['option2']['text'],"John Doe"), replace_in_string(options['option3']['text'],"John Doe"))
        if len(options) == 2:
            two_choices(root, replace_in_string(options['option1']['text'],"John Doe"), replace_in_string(options['option2']['text'],"John Doe"))

def show_response(root):
    #Check of er een respons is op basis van keuze van gebruiker
    #Geen response betekend story_next_moment(root) aanroepen
    #Als er een respons is moet de respons laten zien
    #Vervolgens moet hij story_next_moment(root) aanroepen voor volgende dialog





                options['option2']['text']
            print(f"option 1: {options['option1']['text']}")
            print(f"option 2: {options['option2']['text']}")

            if len(options) == 3:
                print(f"option 3: {options['option3']['text']}")

            choice = input("make your choice: ")



            elif options[f'option{choice}']['response']:
                for responses in options[f'option{choice}']['response']:
                    print(responses)


