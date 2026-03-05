# Import and initialize the pygame library
import pygame

#import pygame.locals for easier access to key coordinates
from pygame.locals import (
    K_UP,
    K_DOWN,
    K_LEFT,
    K_RIGHT,
    K_ESCAPE,
    KEYDOWN,
    QUIT,
)

# Define constants for the screen width and height
SCREEN_WIDTH = 800
SCREEN_HEIGTH = 600

#Define a Player object by extending pygame.sprite.Sprite
#The surface drawn on the screen is now an attribute of "player"
class Player(pygame.sprite.Sprite):
    def __init__(self):
        super(Player, self).__init__()
        self.surf = pygame.Surface((75,25))
        self.surf.fill((225,225,225))
        self.rect = self.surf.get_rect()

    def update(self, pressed_keys):
        if pressed_keys[K_UP]:
            self.rect.move_ip(0,-5)
        if pressed_keys[K_DOWN]:
            self.rect.move_ip(0,5)
        if pressed_keys[K_LEFT]:
            self.rect.move_ip(-5,0)
        if pressed_keys[K_RIGHT]:
            self.rect.move_ip(5,0)

        if self.rect.left < 0:
            self.rect.left = 0
        if self.rect.right > SCREEN_WIDTH:
            self.rect.right = SCREEN_WIDTH
        if self.rect.top < 0:
            self.rect.top = 0
        if self.rect.bottom > SCREEN_HEIGTH:
            self.rect.bottom = SCREEN_HEIGTH

pygame.init()

# Set up the drawing window
screen = pygame.display.set_mode((SCREEN_WIDTH,SCREEN_HEIGTH))

#Instantiate the player. The rectangle
player = Player()

#Run until user asks to quit
running = True

#Main loop
while running:
    #Look at every event in the queue
    for event in pygame.event.get():
        # Did the user hit a key?
        if event.type == KEYDOWN:
            #Was it a Esc Key? if so, stop    
            if event.key == K_ESCAPE:
                running = False
        #Did the user click rthe window close button?
        if event.type == pygame.QUIT:
            running = False

    # Get the set of keys pressed and checked for user input
    pressed_keys = pygame.key.get_pressed()

    # Update the player sprite based on the keypresses
    player.update(pressed_keys)

    # Fill the background
    screen.fill((0,0,0))

    #Draw the player at the center of the screen
    screen.blit(player.surf, player.rect)

    # Update the contents of the display to the screen
    pygame.display.flip()

#Done!
pygame.quit()