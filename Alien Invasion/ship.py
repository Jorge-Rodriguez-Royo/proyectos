import pygame
from pygame.sprite import Sprite

class Ship(Sprite): # Ship inherits from Sprite
    """A class to manage the ship."""

    def __init__(self, ai_game):
        """Initialize the ship and set its starting position."""
        super().__init__() # We need tu use Sprite funcitions
        self.screen = ai_game.screen # We assign the screen to an atribute of Ship
        self.settings = ai_game.settings # We create a settings attribute for Ship, so we can use it in update(). Because we are adjustin the position of the ship by fractions of pixel, we need to assign the position to a variable that store a decimal value. You can use a decimal value to set an attribute of rect, but the rect will only keep the integer portion of that value. To keep track of the ship`s position accurately, we define a new self.x attribute that can hold decimal values (self.x)
        self.screen_rect = ai_game.screen.get_rect() # We access the screenś rect attribute and assign it to self.screen_rect. Doing so allows us to place the ship in the correct lication on the screen

        # Load the ship image and get its rect.
        self.image = pygame.image.load('images/ship.bmp') # We load the image calling pygame.image.load()
        self.rect = self.image.get_rect() # When the image is loaded, we call get_rect() to access the ship surface rect attribute so we can later use ir to place the ship

        # Start each new ship at thr bottom center of the screen
        self.rect.midbottom = self.screen_rect.midbottom # We'll position the ship at the bottom center of the screen

        # Store a decimal value for the ship's horizontal position.
        self.x = float(self.rect.x) # We use a float funcition to convert the value os self.rect.x a devimal assing this value to self.x

        # Movement flag
        self.moving_right = False # we add a self.moving_right attribute in the __init__() and set it to False Initially
        self.moving_left = False

    def update(self):
        """Update the ship's position based on the movement flag."""
        if self.moving_right and self.rect.right < self.screen_rect.right: # This code checks the position of the ship before changing the value of self.x. The code self.rect.right returns the x coordinate of the right edge of the ship's rect. If this value is less than thw value returned by self.screen_rect.right, the ship hasn't reached the right edge of the scrren
           self.x += self.settings.ship_speed # the value of self.x is adjusted by the amount stored in settings.ship_speed
        if self.moving_left and self.rect.left > 0: # This code checks the position of the ship before changing the value of self.x
            self.x -= self.settings.ship_speed # the value of self.x is adjusted by the amount stored in settings.ship_speed

        # Update rect object frim self.x
        self.rect.x = self.x # after self.x has been updated, we use the new value to update self.rect.x, whici controls the position of the ship. Only the integer portion of self.x will be stored in self.rect.x, but that`s fine for displaying the ship

    def blitme(self): 
        """Draw the ship at its current location."""
        self.screen.blit(self.image, self.rect) # the blitme() method draws the image to the screen at the position specified by self.rect

    def center_ship(self):
        """Center the ship on the screen."""
        self.rect.midbottom = self.screen_rect.midbottom
        self.x = float(self.rect.x)
