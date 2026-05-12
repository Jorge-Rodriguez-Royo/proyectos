import pygame

from settings import Settings

class Ship:

    def __init__(self, tl_game):

        self.settings = tl_game.settings

        self.screen = tl_game.screen
        self.screen_rect = self.screen.get_rect()

        self.ship = pygame.image.load('images/ship.bmp')
        self.rect = self.ship.get_rect()
        self.rect.midleft = self.screen_rect.midleft

        self.moving_down = False
        self.moving_up = False



    def update(self):
        self.rect.y = int(self.rect.y)
        if self.moving_down and self.rect.bottom <= self.screen_rect.bottom:
            self.rect.y += self.settings.ship_speed
        if self.moving_up and self.rect.top >= 0:
            self.rect.y -= self.settings.ship_speed


    def blitme(self):
        self.screen.blit(self.ship, self.rect)




