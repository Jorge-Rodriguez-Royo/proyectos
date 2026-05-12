import pygame
import sys

from settings import Settings
from ship import Ship
from bullet import Bullet
from alien import Alien
from scoreboard import Scoreboard


class TiradorLateral:

    def __init__(self):

        pygame.init()

        self.settings = Settings()

        self.screen = pygame.display.set_mode((self.settings.screen_width, self.settings.screen_height))
        pygame.display.set_caption("Tirador Lateral")
        self.clock = pygame.time.Clock()

        self.ship = Ship(self)
        self.ships_left = self.settings.ship_limit
        self.bullets = pygame.sprite.Group() # creamos un grupo vacio para bullets
        self.aliens = pygame.sprite.Group() # creamos un grupo vacio para aliens
        self._create_fleet()

        self.scoreboard = Scoreboard(self)
        self.score = 0

    def run_game(self):

        while True:

            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    sys.exit()
                elif event.type == pygame.KEYDOWN:
                    self._check_keydown_events(event)
                elif event.type == pygame.KEYUP:
                    self._check_keyup_events(event)

            self.screen.fill(self.settings.bg_color)
            self.ship.update()
            self.ship.blitme()
            self.bullets.update()
            for bullet in self.bullets.copy():
                if bullet.rect.left > self.settings.screen_width:
                    self.bullets.remove(bullet)
            for bullet in self.bullets:
                bullet.draw_bullet()

            self._check_fleet_edges()
            self.aliens.update()
            for alien in self.aliens:
                alien.blitme()

            self._check_bullet_alien_collisions()
            self._check_alien_ship_collisions()
            self._check_aliens_left()
            self.scoreboard.show_ships()
            self.scoreboard.show_score()
            self.clock.tick(60)
            pygame.display.flip()

    def _check_keydown_events(self,event):
        if event.key == pygame.K_DOWN:
            self.ship.moving_down = True
        if event.key == pygame.K_UP:
            self.ship.moving_up = True
        if event.key == pygame.K_SPACE:
            if len(self.bullets) < self.settings.bullets_allowed:
                new_bullet = Bullet(self) # realizamos la instancia de bullet
                self.bullets.add(new_bullet) # la añadimos al grupo vacion creado en __init__
        if event.key == pygame.K_q:
            sys.exit()

    def _check_keyup_events(self, event):
        if event.key == pygame.K_DOWN:
            self.ship.moving_down = False
        if event.key == pygame.K_UP:
            self.ship.moving_up = False

    def _create_fleet(self):
        alien = Alien(self)
        alien_width = alien.rect.width
        alien_height = alien.rect.height

        # Calcular número de filas
        available_space_y = self.settings.screen_height - (2 * alien_height)
        number_aliens = available_space_y // (2 * alien_height)

        # Calcular nuero de columnas
        available_space_x = self.settings.screen_width // 2
        number_cols = available_space_x // (2 * alien_width)

        # Crear la flota
        for col in range(number_cols):
            for alien_number in range(number_aliens):

                self._create_alien(alien_number, col) # funcion auxiliar que posiciona cada alien

    def _create_alien(self, alien_number, col):
        alien = Alien(self)
        alien_height = alien.rect.height
        alien_width = alien.rect.width
        alien.rect.y = alien_height + 2 * alien_height * alien_number
        alien.rect.x = self.settings.screen_width - alien_width - 2 * alien_width * col
        self.aliens.add(alien)

    def _check_fleet_edges(self):
        for alien in self.aliens:
            if alien.check_edges():
                self._change_fleet_direction()
                break

    def _change_fleet_direction(self):
        for alien in self.aliens:
            alien.rect.x -= self.settings.alien_speed_x
        self.settings.fleet_direction *= -1

    def _check_bullet_alien_collisions(self):
        collisions = pygame.sprite.groupcollide(self.bullets, self.aliens, True, True)
        if collisions:
            self.score += len(collisions)
        if not self.aliens: # si no quedan aliens devuelve True
            self.bullets.empty()
            self._create_fleet()
            self._increase_speed()
            pygame.time.wait(1000)

    def _increase_speed(self):
        self.settings.alien_speed_y *= 1.1
        self.settings.bullet_speed *= 1.1
        self.settings.ship_speed *= 1.1
            
    def _check_alien_ship_collisions(self):
        if pygame.sprite.spritecollideany(self.ship, self.aliens):
            self._ship_hit()
    
    def _ship_hit(self):
        self.ships_left -= 1 # restamos una vida
        if self.ships_left > 0:
            self.aliens.empty()
            self.bullets.empty()
            self._create_fleet() # creamos una nueva flota
            self.ship.rect.midleft = self.screen.get_rect().midleft # centramos la nave
            pygame.time.wait(1000) # añadimos una pausa de 1 sec
        else:
            sys.exit()

    def _check_aliens_left(self):
        for alien in self.aliens:
            if alien.rect.left <= 0:
                self._ship_hit()
                break


if __name__=="__main__":
    juego = TiradorLateral()
    juego.run_game()
