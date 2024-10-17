from tkinter import *
import pygame


def update_font_size(font_size):
    font_size_value = int(float(font_size))
    sample_text.config(font=("Arial", font_size_value))




def volume_update(volume):
    volume_value_label.config(text=f"volume: {volume}")
    pygame.mixer.music.set_volume(int(volume) / 100)


def update_settings_save(fontsize, volume):
    with open('../data_files/user_app_preferences.txt', 'w') as file:
        file.write(F'{fontsize}::{volume}')


def get_volume():
    with open("../data_files/user_app_preferences.txt", "r") as file:
        line = file.read().strip()
        font, sound = line.split('::')
        return int(sound)


def return_to_main_menu(root, fontsize, volume):
    from main import main_menu
    update_settings_save(fontsize, volume)
    main_menu(root, fontsize)

def open_admin_settings(root, fontsize, volume):
    from admin_functions import create_admin_password_screen
    update_settings_save(fontsize, volume)
    create_admin_password_screen(root, fontsize, volume)



def create_settings_menu(root, fontsize):
    from main import resize_background
    global sample_text
    global volume_value_label
    for widget in root.winfo_children():
        widget.destroy()

    root.title("Settings Menu")

    window_width = root.winfo_screenwidth()
    window_height = root.winfo_screenheight()
    background_image_choose_story = resize_background('../images/lord_background_blur.png', window_width, window_height)
    background_image_blur = Label(root, image=background_image_choose_story)
    background_image_blur.image = background_image_choose_story
    background_image_blur.place(x=0, y=0, relwidth=1, relheight=1)

    volume = get_volume()
    volume_value_label = Label(root, text=f"Volume: {volume}")
    volume_value_label.pack(pady=5)

    volume_slider = Scale(root, from_=0, to=100, orient='horizontal', command=volume_update)
    volume_slider.set(volume)
    volume_slider.pack(pady=10)

    font_label = Label(root, text="Font Size")
    font_label.pack(pady=10)

    font_slider = Scale(root, from_=8, to=30, orient='horizontal', command=update_font_size)
    font_slider.set(fontsize)
    font_slider.pack(pady=10)

    sample_text = Label(root, text="This is the current font size.", font=("Arial", fontsize))
    sample_text.pack(pady=20)

    button_admin_setting = Button(root, text="Enable admin setting", font=("Arial", fontsize), command=lambda: open_admin_settings(root, font_slider.get(), volume_slider.get()))
    button_admin_setting.pack(pady=10)

    return_button = Button(root, text="Save and return to main menu", font=('Arial', fontsize), command=lambda: return_to_main_menu(root, font_slider.get(), volume_slider.get()))
    return_button.place(x=0, y=0)
