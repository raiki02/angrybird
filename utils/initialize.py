import pygame
import warnings


def InitPygame(screensize, title='Angry Birds', init_mixer=True):
    pygame.init()
    if init_mixer:
        try:
            pygame.mixer.init()
        except Exception:
            warnings.warn("pygame.mixer init failed, audio will be disabled")
    screen = pygame.display.set_mode(screensize)
    pygame.display.set_caption(title)
    return screen