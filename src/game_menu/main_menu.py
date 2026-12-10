import pygame

from ..high_score import HighScore


class MainMenu:
    def __init__(self, screen: pygame.Surface, width: int, height: int):
        pygame.font.init()
        self.screen = screen
        self.width = width
        self.height = height
        self.font = pygame.font.Font(None, 36)

    def show(self, high_score: HighScore) -> None:
        def write_text_to_screen(
            txt: str, px: int, py: int,
            color: tuple[int, int, int] = (255, 255, 255)
        ) -> None:
            text_surface = self.font.render(txt, True, color)
            text_rect = text_surface.get_rect(center=(px, py))
            self.screen.blit(text_surface, text_rect)

        self.screen.fill("black")

        write_text_to_screen(
            "PAC-MAN", self.width // 2, 200, (255, 255, 0)
        )
        write_text_to_screen(
            "Press SPACE to start", self.width // 2, 250
        )
        write_text_to_screen(
            "High Scores", self.width // 2, 300
        )

        for i, entry in enumerate(high_score.entries):
            write_text_to_screen(
                f"{i + 1}. {entry['name']} ({entry['score']})",
                self.width // 2, 340 + (30 * i)
            )
