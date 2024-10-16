import pygame

pygame.mixer.init()

def play_main_menu_music():
    pygame.mixer.music.load("audio/The Lord of the Rings Soundtrack ｜ Main theme ｜ Howard Shore.mp3")
    pygame.mixer.music.play(loops = -1)
    volume = pygame.mixer.music.set_volume(0.5) #Als op de meter in settings 0 staat staat hier ook 0. Als in de settings 100 staat, staat hier 1.

def stop_main_menu_music():
    pygame.mixer.music.stop()
