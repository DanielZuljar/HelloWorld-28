import json
from tkinter import *


def get_json_data(file_name):
    with open(file_name, 'r') as file:
        return json.load(file)


def replace_in_string(dialogue, name):
    return dialogue.replace("[Character]", name)


def run_story(root, story_number):
    json_data = get_json_data("data.json")
    story_data = json_data['story_data'][f'story_{story_number}']
    story_choices = story_data['choices']

    progress_story(root, story_choices, 0)


def progress_story(root, story_choices, choice_index):
    if choice_index >= len(story_choices):
        return

    choice_data = story_choices[choice_index]
    dialogue = replace_in_string(" ".join(choice_data['dialogue']), "John Doe")
    options = choice_data['options']
    num_choices = len(options)

    if num_choices == 2:
        two_choices(root, options['option1']['text'], options['option2']['text'], dialogue, story_choices, choice_index)
    elif num_choices == 3:
        three_choices(root, options['option1']['text'], options['option2']['text'], options['option3']['text'],
                      dialogue, story_choices, choice_index)


# Hier komen de responses
def no_choice(root, response, story_choices, choice_index):
    for widget in root.winfo_children():
        widget.destroy()

    dialogue_label = Label(root, text=response, bg="red", font=('Helvetica', 12))
    dialogue_label.place(relx=0.4, rely=0.85)

    next_button = Button(root, text="Next", padx=50, pady=20, bg="green",
                         command=lambda: progress_story(root, story_choices, choice_index + 1))
    next_button.place(relx=0.4, rely=0.7)

    print(response)


def two_choices(root, choice1_text, choice2_text, dialogue, story_choices, choice_index):
    for widget in root.winfo_children():
        widget.destroy()

    dialogue_label = Label(root, text=dialogue, bg="red", font=('Helvetica', 12))
    dialogue_label.place(relx=0.4, rely=0.85)

    choice_1_btn = Button(root, text=choice1_text, padx=150, pady=50, bg="blue",
                          command=lambda: handle_choice(root, story_choices, choice_index, 'option1'))
    choice_2_btn = Button(root, text=choice2_text, padx=150, pady=50, bg="blue",
                          command=lambda: handle_choice(root, story_choices, choice_index, 'option2'))

    choice_1_btn.place(relx=0.1, rely=0.125)
    choice_2_btn.place(relx=0.6, rely=0.125)


def three_choices(root, choice1_text, choice2_text, choice3_text, dialogue, story_choices, choice_index):
    for widget in root.winfo_children():
        widget.destroy()

    dialogue_label = Label(root, text=dialogue, bg="red", font=('Helvetica', 12))
    dialogue_label.place(relx=0.4, rely=0.85)

    choice_1_btn = Button(root, text=choice1_text, padx=125, pady=50, bg="blue",
                          command=lambda: handle_choice(root, story_choices, choice_index, 'option1'))
    choice_2_btn = Button(root, text=choice2_text, padx=125, pady=50, bg="blue",
                          command=lambda: handle_choice(root, story_choices, choice_index, 'option2'))
    choice_3_btn = Button(root, text=choice3_text, padx=125, pady=50, bg="blue",
                          command=lambda: handle_choice(root, story_choices, choice_index, 'option3'))

    choice_1_btn.place(relx=0.075, rely=0.125)
    choice_2_btn.place(relx=0.675, rely=0.125)
    choice_3_btn.place(relx=0.375, rely=0.125)


def handle_choice(root, story_choices, choice_index, selected_option_key):
    options = story_choices[choice_index]['options']
    selected_option = options[selected_option_key]

    if selected_option['response']:
        print("Displaying response...")
        no_choice(root, selected_option['response'][0], story_choices,
                  choice_index)
    elif selected_option['battle']:
        print("Start battle here")

        progress_story(root, story_choices, choice_index + 1)
    else:
        progress_story(root, story_choices, choice_index + 1)


root = Tk()
root.geometry("800x600")
run_story(root, 1)
root.mainloop()
