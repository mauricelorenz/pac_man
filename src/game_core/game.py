import pygame
from .game_levels import GameLevel
from .pac_man import PacMan
from .ghost import Ghost, GhostType
from ..config import Config
from ..game_menu.main_menu import MainMenu
from ..high_score import HighScore


class CoreGameEngine:
    def __init__(
        self,
        config: Config,
        width: int = 1280,
        height: int = 800
    ):
        if width <= 0 or height <= 0:
            raise ValueError(
                "width and height of window can't be zero or negative"
            )
        if config is None:
            raise ValueError("The config can not be None")
        pygame.init()

        self.w_wdith = width
        self.w_height = height
        self.screen = pygame.display.set_mode((width, height))
        self.clock = pygame.time.Clock()
        self.running = True
        self.show_main_menu = True
        self.game_level = GameLevel(self.screen)
        self.pacman: None | PacMan = None
        self.ghosts: list[Ghost] = []
        self.game_config = config
        self.menu = MainMenu(self.screen, width, height)

    def run_loop(self, high_score: HighScore) -> None:
        while self.running:

            self.handle_events()

            # RENDER YOUR GAME HERE
            if self.show_main_menu:
                self.menu.show(high_score)
            else:
                self.load_game_levels()

            # flip() the display to put your work on screen
            pygame.display.flip()

            self.clock.tick(60)  # limits FPS to 60
        self.release_resources()

    def release_resources(self) -> None:
        pygame.font.quit()
        pygame.quit()

    def handle_events(self) -> None:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.running = False
        keys = pygame.key.get_pressed()
        if keys[pygame.K_SPACE]:
            self.show_main_menu = False
        if self.pacman:
            self.pacman.handle_user_input(keys)

    def load_game_levels(self) -> None:
        if not self.pacman:
            self.pacman = PacMan(7, 3, 15, 15, self.screen, self.game_level)
            self.ghosts = [
                Ghost(6, 9, 15, self.screen, self.game_level, self.pacman),
                Ghost(
                    6, 5, 15,
                    self.screen, self.game_level,
                    self.pacman, GhostType.SPEEDY
                ),
                Ghost(
                    6, 6, 15,
                    self.screen, self.game_level,
                    self.pacman, GhostType.CLYDE
                ),
                Ghost(
                    6, 8, 15,
                    self.screen, self.game_level,
                    self.pacman, GhostType.BASHFUL
                )
            ]

        self.game_level.run()
        self.pacman.draw()
        for ghost in self.ghosts:
            ghost.draw()
