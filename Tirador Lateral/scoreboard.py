import pygame

class Scoreboard:

    def __init__(self, tl_game):
        
        self.screen = tl_game.screen # cargamos las propiedades de la pantalla del juego
        self.screen_rect = self.screen.get_rect() # accedemos a la pantalla

        self.ship = pygame.image.load('images/ship.bmp')
        self.rect = self.ship.get_rect()
        self.rect.topright = self.screen_rect.topright

        self.tl_game = tl_game
        self.font = pygame.font.SysFont(None, 48) # para escribir texto en pygame screen

    def show_ships(self):
        for ship_number in range(self.tl_game.ships_left - 1):
            self.rect.topright = (self.screen_rect.right - ship_number * (self.rect.width + 5), self.screen_rect.top)
            self.screen.blit(self.ship, self.rect)

    def show_score(self):
        score_str = str(self.tl_game.score)
        self.score_image = self.font.render(score_str, True, (0, 0, 0))
        self.score_rect = self.score_image.get_rect()
        self.score_rect.topleft = self.screen_rect.topleft
        self.screen.blit(self.score_image, self.score_rect)
