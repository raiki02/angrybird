"""通用工具函数"""

import sys
import pygame


def QuitGame(use_pygame=True):
    """退出游戏"""
    if use_pygame: pygame.quit()
    sys.exit()