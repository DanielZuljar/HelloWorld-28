from tkinter import *
from PIL import Image, ImageTk
from character_functions import create_choose_character_screen
from main import resize_background
from game_text_pages import add_back_to_main_menu_button


def return_to_main_menu(root, fontsize):
    from main import main_menu
    main_menu(root, fontsize)


story_ids = {
    'story_1': 'Adventure through Rivendell',
    'story_2': 'Adventure through Mirkwood',
    'story_3': 'Adventure through Fangorn Forest'
}


def open_new_page(root, story_id, fontsize):
    for widget in root.winfo_children():
        widget.destroy()

    window_width = root.winfo_screenwidth()
    window_height = root.winfo_screenheight()
    background_image_choose_story = resize_background('../Images/background_image_2_blur.png', window_width, window_height)
    background_image_blur = Label(root, image=background_image_choose_story)
    background_image_blur.image = background_image_choose_story
    background_image_blur.place(x=0, y=0, relwidth=1, relheight=1)


    new_label = Label(root, text=f"Your current selected story is... {story_ids[story_id]}", font=('Arial', fontsize))
    new_label.pack(pady=150)

    continue_button = Button(root, text="Continue", command=lambda: create_choose_character_screen(root, fontsize, story_id), font=('Arial', fontsize))
    continue_button.pack(pady=10)

    back_button = Button(root, text="Back To All stories", command=lambda: choose_story_menu(root, fontsize), font=('Arial', fontsize))
    back_button.pack(pady=10)

    return_button = Button(root, text="Return to main menu", font=("Arial", fontsize), command=lambda: return_to_main_menu(root, fontsize))
    return_button.place(x=1, y=1)
    add_back_to_main_menu_button(root, fontsize)



def choose_story_menu(root, fontsize):
    for widget in root.winfo_children():
        widget.destroy()

    add_back_to_main_menu_button(root, fontsize)


    window_width = root.winfo_screenwidth()
    window_height = root.winfo_screenheight()
    background_image_choose_story = resize_background('../images/background_image_2_blur.png', window_width, window_height)
    background_image_blur = Label(root, image=background_image_choose_story)
    background_image_blur.image = background_image_choose_story
    background_image_blur.place(x=0, y=0, relwidth=1, relheight=1)

    adventure_text_image = Image.open("../Images/adventure_txt.png")
    adventure_text_resized_image = adventure_text_image.resize((600, 150))
    adventure_text_photo = ImageTk.PhotoImage(adventure_text_resized_image)
    adventure_text_label = Label(root, image=adventure_text_photo, bg='#b5a891')
    adventure_text_label.image = adventure_text_photo
    adventure_text_label.pack(pady=50)

    # story 1 code voor de knopjes en fotos
    story_1_frame = Frame(bg='gray')
    story_1_text = Label(story_1_frame, text="Adventure through Rivendell", font=('Arial', fontsize), bg='gray')
    story_1_text.pack(side=TOP)

    story_1_image = Image.open("../images/Rivendell_-_The_Hobbit.PNG")
    story_1_resized_image = story_1_image.resize((480, 196))
    story_1_clickable_to_progress_picture = ImageTk.PhotoImage(story_1_resized_image)
    button_story_1_pressable = Button(story_1_frame, image=story_1_clickable_to_progress_picture, command=lambda: open_new_page(root, 'story_1', fontsize), bg='gray')
    button_story_1_pressable.pack(side=TOP)
    story_1_frame.pack(side=LEFT, padx=5)
    story_1_frame.image = story_1_clickable_to_progress_picture

    # story 2 code voor de knopjes en fotos
    story_2_frame = Frame(bg='gray')
    story_2_text = Label(story_2_frame, text="Adventure through Mirkwood", font=('Arial', fontsize), bg='gray')
    story_2_text.pack(side=TOP)

    story_2_image = Image.open("../images/lord+of+the+rings+places+mirkwood.png")
    story_2_resized_image = story_2_image.resize((480, 196))
    story_2_clickable_to_progress_picture = ImageTk.PhotoImage(story_2_resized_image)
    button_story_2_pressable = Button(story_2_frame, image=story_2_clickable_to_progress_picture, command=lambda: open_new_page(root, 'story_2', fontsize), bg='gray')
    button_story_2_pressable.pack(side=TOP)
    story_2_frame.pack(side=LEFT, padx=5)
    story_2_frame.image = story_2_clickable_to_progress_picture

    # story 3 code voor de knopjes en fotos
    story_3_frame = Frame(bg='gray')
    story_3_text = Label(story_3_frame, text="Adventure through Fangorn Forest", font=('Arial', fontsize), bg='gray')
    story_3_text.pack(side=TOP)

    story_3_image = Image.open("../images/TTTFangornForest.png")
    story_3_resized_image = story_3_image.resize((480, 196))
    story_3_clickable_to_progress_picture = ImageTk.PhotoImage(story_3_resized_image)
    button_story_3_pressable = Button(story_3_frame, image=story_3_clickable_to_progress_picture, command=lambda: open_new_page(root, 'story_3', fontsize), bg='gray', fg='white')
    button_story_3_pressable.pack(side=TOP)
    story_3_frame.pack(side=LEFT, padx=5)
    story_3_frame.image = story_3_clickable_to_progress_picture

    return_button = Button(root, text="Return to main menu", font=("Arial", fontsize), command=lambda: return_to_main_menu(root, fontsize))
    return_button.place(x=1, y=1)
    add_back_to_main_menu_button(root, fontsize)


