import pygame

from settings import Settings

class Alien(pygame.sprite.Sprite):

    def __init__(self, tl_game):

        super().__init__() # heredar atributos de pygame.sprite.Sprite()
        self.settings = tl_game.settings

        self.screen = tl_game.screen # asignamos la pantalla a self.screen
        self.screen_rect = self.screen.get_rect() # obtenemos atributos de la pantalla, dimensiones etc

        self.alien = pygame.image.load('images/alien.bmp') # cargamos la imagen en self.alien
        self.rect = self.alien.get_rect() # asignamos un rectangulo a la imagen
        self.rect.midright = self.screen_rect.midright # posicionamos el alien en el lado derecho de la pantalla

    def update(self):
        self.rect.y += self.settings.alien_speed_y * self.settings.fleet_direction

    def check_edges(self):

        if self.rect.bottom >= self.screen_rect.bottom:
            return True
        elif self.rect.top <= 0:
            return True
        return False

    def blitme(self):
        self.screen.blit(self.alien, self.rect)

