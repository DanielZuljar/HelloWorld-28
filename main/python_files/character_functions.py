from fileinput import filename
from tkinter import *
from main import main_menu
from PIL import Image, ImageTk
from game_text_pages import run_story
from data import get_json_data, add_character_to_json
from game_text_pages import add_back_to_main_menu_button

global user_has_not_created_character
user_has_not_created_character = True


def return_to_main_menu(root, fontsize):
    main_menu(root, fontsize)


def create_choose_character_screen(root, fontsize, story_id):
    from main import resize_background
    for widget in root.winfo_children():
        widget.destroy()

    window_width = root.winfo_screenwidth()
    window_height = root.winfo_screenheight()
    choose_char_background_image1 = resize_background("../Images/background_image_2_blur.png", window_width, window_height)
    choose_char_background_label = Label(root, image=choose_char_background_image1)
    choose_char_background_label.image = choose_char_background_image1
    choose_char_background_label.place(x=0, y=0, relwidth=1, relheight=1)

    root.title("Choose Character")
    choose_character_label = Label(text="Choose your character!")
    choose_character_label.pack(pady=10)

    frodo_image = Image.open('../images/frodo_baggings_profile.png')
    frodo_image_resized = frodo_image.resize((230, 230))
    frodo_image_clickable = ImageTk.PhotoImage(frodo_image_resized)
    frodo_image_frame = Frame(root)
    frodo_image_frame.pack(side=LEFT, pady=20)
    button_frodo = Button(frodo_image_frame, image=frodo_image_clickable,
                          command=lambda: choose_character(root, story_id, "Frodo Baggings", fontsize))
    button_frodo.pack(pady=10)
    label_frodo = Label(frodo_image_frame, text="Frodo", font=("Arial", fontsize))
    label_frodo.pack()

    gandalf_image = Image.open('../images/gandalf_gray_profile.png')
    gandalf_image_resized = gandalf_image.resize((230, 230))
    gandalf_image_clickable = ImageTk.PhotoImage(gandalf_image_resized)
    gandalf_image_frame = Frame(root)
    gandalf_image_frame.pack(side=LEFT, pady=20)
    button_gandalf = Button(gandalf_image_frame, image=gandalf_image_clickable,
                            command=lambda: choose_character(root, story_id, "Gandalf the Grey", fontsize))
    button_gandalf.pack(pady=10)
    label_gandalf = Label(gandalf_image_frame, text="Gandalf", font=("Arial", fontsize))
    label_gandalf.pack()

    smeagol_image = Image.open('../images/smeagol_profile.png')
    smeagol_image_resized = smeagol_image.resize((230, 230))
    smeagol_image_clickable = ImageTk.PhotoImage(smeagol_image_resized)
    smeagol_image_frame = Frame(root)
    smeagol_image_frame.pack(side=LEFT, pady=20)
    button_smeagol = Button(smeagol_image_frame, image=smeagol_image_clickable,
                            command=lambda: choose_character(root, story_id, "Smeagol", fontsize))
    button_smeagol.pack(pady=10)
    label_smeagol = Label(smeagol_image_frame, text="Smeagol", font=("Arial", fontsize))
    label_smeagol.pack()

    legolas_image = Image.open('../images/legolas_profile.png')
    legolas_image_resized = legolas_image.resize((230, 230))
    legolas_image_clickable = ImageTk.PhotoImage(legolas_image_resized)
    legolas_image_frame = Frame(root)
    legolas_image_frame.pack(side=LEFT, pady=20)
    button_legolas = Button(legolas_image_frame, image=legolas_image_clickable,
                            command=lambda: choose_character(root, story_id, "Legolas", fontsize))
    button_legolas.pack(pady=10)
    label_legolas = Label(legolas_image_frame, text="Legolas", font=("Arial", fontsize))
    label_legolas.pack()

    gimli_image = Image.open('../images/gimli_profile.png')
    gimli_image_resized = gimli_image.resize((230, 230))
    gimli_image_clickable = ImageTk.PhotoImage(gimli_image_resized)
    gimli_image_frame = Frame(root)
    gimli_image_frame.pack(side=LEFT, pady=20)
    button_gimli = Button(gimli_image_frame, image=gimli_image_clickable,
                          command=lambda: choose_character(root, story_id, "Gimli", fontsize))
    button_gimli.pack(pady=10)
    label_gimli = Label(gimli_image_frame, text="Gimli", font=("Arial", fontsize))
    label_gimli.pack()

    custom_char_image = Image.open('../images/custom_char.png')
    custom_char_image_resized = custom_char_image.resize((230, 230))
    custom_char_image_clickable = ImageTk.PhotoImage(custom_char_image_resized)
    custom_char_image_frame = Frame(root)
    custom_char_image_frame.pack(side=LEFT, pady=20)
    button_custom_character = Button(custom_char_image_frame, image=custom_char_image_clickable,
                                     command=lambda: custom_character_saved(root, fontsize, story_id))
    button_custom_character.pack(pady=10)
    label_custom_character = Label(custom_char_image_frame, text="Custom character", font=("Arial", fontsize))
    label_custom_character.pack()


    frodo_image_frame.image = frodo_image_clickable
    gandalf_image_frame.image = gandalf_image_clickable
    smeagol_image_frame.image = smeagol_image_clickable
    legolas_image_frame.image = legolas_image_clickable
    gimli_image_frame.image = gimli_image_clickable
    custom_char_image_frame.image = custom_char_image_clickable
    add_back_to_main_menu_button(root, fontsize)



def choose_character(root, story_id, character, fontsize):
    run_story(root, story_id, character, fontsize)
    pass


def update_weapon_description(weapon_list, current_weapon):
    for item in weapon_list:
        if current_weapon == item:
            item_description_text.config(text=weapon_list.get(item))


def update_succes_state(text, succes):
    if succes:
        color = "green"
    else:
        color = "red"
    error_text_message.config(text=text, fg=color)


def get_weapon_list_and_description(filename):
    weapon_info = {}
    weapon_names = []
    weapons = get_json_data(filename)["weapons"]
    for weapon in weapons:
        weapon_info[weapon["name"]] = weapon["description"]
        weapon_names.append(weapon["name"])
    return weapon_info, weapon_names

def custom_character_saved(root, fontsize, story_id):
    for widget in root.winfo_children():
        widget.destroy()
    custom_users_created_buttons = []
    for users in get_json_data("../data_files/data.json")["characters"]:
        if users["id"] <= 5:
            continue
        button = Button(root, text=users["name"], font=("Arial", fontsize), command=lambda name=users["name"] : choose_character(root, story_id, name, fontsize))
        button.pack(pady=20)
        custom_users_created_buttons.append(button)
    create_new_character_button = Button(root, text="Create new character", font=("Arial", fontsize), command=lambda : make_new_character(root,fontsize,story_id))
    create_new_character_button.pack(side=RIGHT, padx=30)
    add_back_to_main_menu_button(root, fontsize)


def make_new_character(root, fontsize, story_id):
    global item_description_text
    global error_text_message
    for widget in root.winfo_children():
        widget.destroy()
    centered_frame = Frame(root)
    centered_frame.place(relx=0.5, rely=0.5, anchor=CENTER)

    username_text = Label(centered_frame, text="What is your character name?", font=("Arial", fontsize))
    username_input = Entry(centered_frame, font=("Arial", fontsize))
    username_text.pack()
    username_input.pack()

    description_text = Label(centered_frame, text="What is your character's description?", font=("Arial", fontsize))
    description_input = Entry(centered_frame, font=("Arial", fontsize))
    description_text.pack()
    description_input.pack()

    race_list = ["Dwarf", "Human", "Elf", "Hobbit", "Ent", "Istari"]
    choose_race_text = Label(centered_frame, text="What is your character's race?", font=("Arial", fontsize))
    selected_race = StringVar(centered_frame)
    selected_race.set("Choose an option")
    choose_race_text.pack()
    selected_race_choice = OptionMenu(centered_frame, selected_race, *race_list)
    selected_race_choice.pack()

    weapon_info, weapon_names = get_weapon_list_and_description("../data_files/data.json")
    choose_item_text = Label(centered_frame, text="What item do you choose?", font=("Arial", fontsize))
    selected_item = StringVar(centered_frame)
    selected_item.set("Choose an option")
    selected_item_choice = OptionMenu(centered_frame, selected_item, *weapon_names,
                                      command=lambda _: update_weapon_description(weapon_info, selected_item.get()))
    item_description_text = Label(centered_frame, text="", font=("Arial", fontsize))
    choose_item_text.pack()
    selected_item_choice.pack()
    item_description_text.pack()

    confirm_button = Button(centered_frame, text="Save character and play", font=("Arial", fontsize),
                            command=lambda: save_character_and_play(username_input.get(), description_input.get(),
                                                                    selected_race.get(), selected_item.get(), root,
                                                                    fontsize, story_id))
    confirm_button.pack()

    error_text_message = Label(centered_frame, text="", font=("Arial", fontsize), fg="red")
    error_text_message.pack()
    add_back_to_main_menu_button(root, fontsize)


def save_character_and_play(username, description, race, item, root, fontsize, story_id):
    if user_has_not_created_character:
        if username == "":
            update_succes_state("Please choose a username.", False)
            return
        if description == "":
            update_succes_state("Please choose a description.", False)
            return
        if race == "Choose an option":
            update_succes_state("Please choose a race.", False)
            return
        if item == "Choose an option":
            update_succes_state("Please choose a item.", False)
            return
        update_succes_state("", False)
        users = get_json_data("../data_files/data.json")["characters"]
        existing_users = []
        for user in users:
            existing_users.append(user["name"])
        if username in existing_users:
            update_succes_state("That character already exists", False)
            return
        new_character = {"id": len(users) + 1,
                         "name": username,
                         "description": description,
                         "species": race,
                         "stats":
                             {"health": 15,
                              "attack": 13,
                              "defense": 11}}
        add_character_to_json("../data_files/data.json", new_character)
        update_succes_state("Je character is sucessvol aangemaakt! Je word automatisch doorgestuurd naar het spel",
                            True)
        choose_character(root, story_id, username, fontsize)
