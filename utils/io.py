import pygame
import warnings


class PygameResourceLoader():
    """负责统一加载游戏中的图像、音效、字体和背景音乐"""
    def __init__(self, image_paths_dict=None, sound_paths_dict=None, font_paths_dict=None, bgm_path=None, **kwargs):
        self.bgm_path = bgm_path
        self.font_paths_dict = font_paths_dict
        self.image_paths_dict = image_paths_dict
        self.sound_paths_dict = sound_paths_dict
        self.fonts = self.fontload(font_paths_dict)
        self.images = self.defaultload(image_paths_dict, pygame.image.load)
        try:
            self.sounds = self.defaultload(sound_paths_dict, pygame.mixer.Sound)
        except Exception:
            self.sounds = {}
            warnings.warn("pygame.mixer not available, sound effects disabled")
    def defaultload(self, resources_dict, load_func):
        """通用资源加载 - 递归加载字典中的图片/音效路径"""
        if resources_dict is None: return dict()
        assert isinstance(resources_dict, dict)
        resources = dict()
        for key, value in resources_dict.items():
            if isinstance(value, dict):
                resources[key] = self.defaultload(value, load_func)
            elif isinstance(value, list):
                resources[key] = list()
                for path in value: resources[key].append(load_func(path))
            else:
                resources[key] = load_func(value)
        return resources

    def fontload(self, font_paths_dict):
        """字体加载 - 支持系统字体和外部 TTF 字体"""
        if font_paths_dict is None: return dict()
        assert isinstance(font_paths_dict, dict)
        fonts = dict()
        for key, value in font_paths_dict.items():
            if not value.get('system_font', False):
                fonts[key] = pygame.font.Font(value['name'], value['size'])
            else:
                fonts[key] = pygame.font.SysFont(value['name'], value['size'])
        return fonts

    def playbgm(self):
        """开始播放背景音乐（循环）"""
        try:
            pygame.mixer.music.load(self.bgm_path)
            pygame.mixer.music.play(-1, 0.0)
        except Exception:
            warnings.warn("Cannot play BGM: pygame.mixer not available")