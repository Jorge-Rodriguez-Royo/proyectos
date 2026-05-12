class Settings:

    def __init__(self):

        # Pantalla
        self.screen_width = 1200
        self.screen_height = 800
        self.bg_color = (230, 230, 230)

        # Nave
        self.ship_speed = 3
        self.ship_limit = 3

        # Balas
        self.bullet_width = 15
        self.bullet_height = 3
        self.bullet_speed = 6
        self.bullet_color = (0, 0, 255)
        self.bullets_allowed = 3

        # Alien
        self.alien_speed_y = 3
        self.alien_speed_x = 10
        self.fleet_direction = 1 # 1 hacia abajo, -1 hacia arriba
