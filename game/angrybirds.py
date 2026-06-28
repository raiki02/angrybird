
import os
import pygame
from utils import QuitGame
from base import PygameBaseGame
from .modules import GameLevels, Pig, Bird, Block, Slingshot, Slab, Button, Label


class Config:
    rootdir = os.path.split(os.path.abspath(__file__))[0]
    FPS = 60
    SCREENSIZE = (1400, 700)
    TITLE = 'Angry Birds'
    BACKGROUND_COLOR = (51, 51, 51)
    BGM_PATH = os.path.join(rootdir, 'resources/audios/bgm.ogg')
    IMAGE_PATHS_DICT = {
        'pig': [
            os.path.join(rootdir, 'resources/images/pig_1.bmp'),
            os.path.join(rootdir, 'resources/images/pig_2.bmp'),
            os.path.join(rootdir, 'resources/images/pig_damaged.bmp'),
        ],
        'bird': [
            os.path.join(rootdir, 'resources/images/bird.bmp'),
        ],
        'wall': [
            os.path.join(rootdir, 'resources/images/wall_horizontal.bmp'),
            os.path.join(rootdir, 'resources/images/wall_vertical.bmp'),
        ],
        'block': [
            os.path.join(rootdir, 'resources/images/block.bmp'),
            os.path.join(rootdir, 'resources/images/block_destroyed.bmp'),
        ]
    }
    FONT_PATHS_DICT_NOINIT = {
        'Comic_Kings': os.path.join(rootdir, 'resources/fonts/Comic_Kings.ttf'),
        'arfmoochikncheez': os.path.join(rootdir, 'resources/fonts/arfmoochikncheez.ttf'),
    }


class AngryBirdsGame(PygameBaseGame):
    def __init__(self, **kwargs):
        self.cfg = Config
        super(AngryBirdsGame, self).__init__(config=self.cfg, **kwargs)

    def run(self):
        """启动游戏 - 显示主菜单"""
        screen, resource_loader, cfg = self.screen, self.resource_loader, self.cfg
        resource_loader.playbgm()

        def startgame():
            game_levels = GameLevels(cfg, resource_loader, screen)
            game_levels.start()

        components = pygame.sprite.Group()
        title_label = Label(screen, 500, 100, 400, 200)
        title_label.addtext('ANGRY BIRDS', 55, cfg.FONT_PATHS_DICT_NOINIT['arfmoochikncheez'], (236, 240, 241))
        components.add(title_label)

        start_btn = Button(screen, 400, 400, 260, 100, startgame, (244, 208, 63), (247, 220, 111))
        start_btn.addtext('START GAME', 38, cfg.FONT_PATHS_DICT_NOINIT['arfmoochikncheez'], cfg.BACKGROUND_COLOR)
        components.add(start_btn)

        quit_btn = Button(screen, 740, 400, 260, 100, QuitGame, (241, 148, 138), (245, 183, 177))
        quit_btn.addtext('QUIT', 38, cfg.FONT_PATHS_DICT_NOINIT['arfmoochikncheez'], cfg.BACKGROUND_COLOR)
        components.add(quit_btn)

        clock = pygame.time.Clock()
        while True:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    QuitGame()
                elif event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_q:
                        QuitGame()
                elif event.type == pygame.MOUSEBUTTONDOWN:
                    if start_btn.selected():
                        start_btn.action()
                    elif quit_btn.selected():
                        quit_btn.action()
            screen.fill(cfg.BACKGROUND_COLOR)
            for component in components:
                component.draw()
            pygame.display.update()
            clock.tick(cfg.FPS)
