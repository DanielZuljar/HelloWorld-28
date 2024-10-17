import pygame
from settings_functions import get_volume
def play_main_menu_music():
    pygame.mixer.init()
    pygame.mixer.music.load("../audio/The Lord of the Rings Soundtrack ｜ Main theme ｜ Howard Shore.mp3")
    pygame.mixer.music.play(loops = -1)
    pygame.mixer.music.set_volume(get_volume()/100)

def stop_main_menu_music():
    pygame.mixer.music.stop()
