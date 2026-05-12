import pygame.font
from pygame.sprite import Group

from ship import Ship

class Scoreboard:
    """A class to report scoring information."""

    def __init__(self, ai_game):
        """Initialize scorekeeping attributes."""
        self.ai_game = ai_game
        self.screen = ai_game.screen
        self.screen_rect = self.screen.get_rect()
        self.settings = ai_game.settings
        self.stats =  ai_game.stats

        # Font settings for scoring information.
        self.text_color = (30, 30, 30)
        self.font = pygame.font.SysFont(None, 48)

        # Prepare de initial score image.
        self.prep_score()
        self.prep_high_score() # We need a new method to prepare the high score image
        self.prep_level() # We need a new method to prp_level() from __init()
        self.prep_ships() # We need it to create some prep_ships

    def prep_ships(self):
        """Show how many ships are left."""
        self.ships = Group() # create an empty group self.ships, to hold the ships instances
        for ship_number in range(self.stats.ships_left): # We create a new ship and set each ship's x coordinate value so the ships appear next to each othet with a 10 pixels margin
            ship = Ship(self.ai_game)
            ship.rect.x = 10 + ship_number * ship.rect.width
            ship.rect.y = 10
            self.ships.add(ship)

    def prep_level(self):
        """Turn the levbel into a rendered image."""
        level_str = str(self.stats.level)
        self.level_image = self.font.render(level_str, True, self.text_color, self.settings.bg_color) # Create an image drom the value stored in stats.level

        # Position the level below the score.
        self.level_rect = self.level_image.get_rect()
        self.level_rect.right = self.score_rect.right # Sets the image's right attribute to match the score's right attribute
        self.level_rect.top = self.score_rect.bottom + 10 # Setos the top attribute 10 pixels beneath thr bottom of the score image to leave space between the score and the level


    def prep_high_score(self):
        """Turn the hight score into a rendered image."""
        high_score = round(self.stats.high_score, -1) # 1
        high_score_str = "{:,}".format(high_score)
        self.high_score_image = self.font.render(high_score_str, True, self.text_color, self.settings.bg_color)

        # Center the high score at the top of the screen.
        self.high_score_rect = self.high_score_image.get_rect()
        self.high_score_rect.centerx = self.screen_rect.centerx
        self.high_score_rect.top = self.score_rect.top

    def prep_score(self):
        """Turn the score into a rendered image."""
        rounded_score = round(self.stats.score, -1) # when you pass a negative number as the second argument, round() will round the value to the nearest 10, 100, 1000, and so on
        score_str = "{:,}".format(rounded_score) # tells Python to insert commas into numbers when converting a numerical value to a string
        self.score_image = self.font.render(score_str, True, self.text_color, self.settings.bg_color)

        # Display ths score at the top right of the screen.
        self.score_rect = self.score_image.get_rect()
        self.score_rect.right = self.screen_rect.right - 20
        self.score_rect.top = 20

    def check_high_score(self):
        """Check to see if there's a new high score."""
        if self.stats.score > self.stats.high_score:
            self.stats.high_score = self.stats.score
            self.prep_high_score()

    def show_score(self):
        """Draw score, level and ships to the screen."""
        self.screen.blit(self.score_image, self.score_rect)
        self.screen.blit(self.high_score_image, self.high_score_rect)
        self.screen.blit(self.level_image, self.level_rect)
        self.ships.draw(self.screen)
