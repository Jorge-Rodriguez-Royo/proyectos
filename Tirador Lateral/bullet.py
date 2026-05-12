import pygame

from settings import Settings

class Bullet(pygame.sprite.Sprite): # hace la clase Bullet una subclase de la clase pygame.sprite.Sprite

    def __init__(self, tl_game):


        super().__init__() # asignamos los valores init en la clase pygame.sprite.Sprite
        self.settings = tl_game.settings # instancia de Settings para poder acceder a sus metodos y atributos
        self.screen = tl_game.screen
        self.rect = pygame.Rect(0, 0, self.settings.bullet_width, self.settings.bullet_height) # creamos el rectangulo de la bala sin imagen
        self.rect.midleft = tl_game.ship.rect.midright

    def update(self):
        self.rect.x += self.settings.bullet_speed

    def draw_bullet(self):
        pygame.draw.rect(self.screen, self.settings.bullet_color, self.rect)

