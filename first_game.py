# Import and initialize the pygame library
from ast import Add

import pygame
import random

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

class Enemy(pygame.sprite.Sprite):
    def __init__(self):
        super().__init__()
        self.surf = pygame.Surface((20,10))
        self.surf.fill((200,200,200))
        self.rect = self.surf.get_rect( center = (random.randint(SCREEN_WIDTH + 20, SCREEN_WIDTH +100), random.randint(0, SCREEN_HEIGTH)))
        self.speed = random.randint(5,20)

    def update(self):
        self.rect.move_ip(-self.speed, 0)
        if self.rect.right < 0:
            #Remove sprite from every group were it belongs
            self.kill()


pygame.init()

# Set up the drawing window
screen = pygame.display.set_mode((SCREEN_WIDTH,SCREEN_HEIGTH))

# Create a custom event for adding a new enemy
ADDENEMY = pygame.USEREVENT + 1
pygame.time.set_timer(ADDENEMY, 250)

#Instantiate the player. The rectangle
player = Player()

#Create a group that holds enemy sprites and all sprites
# - enemis is used for collision detection and position updates
# - all sprites is used for rendering
enemies = pygame.sprite.Group()
all_sprites = pygame.sprite.Group()
all_sprites.add(player)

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
        elif event.type == pygame.QUIT:
            running = False

        # Add enemy? 
        elif event.type == ADDENEMY:
            #create new enemy and add it to sprite group
            new_enemy = Enemy()
            enemies.add(new_enemy)
            all_sprites.add(new_enemy)

    clock = pygame.time.Clock()

    # Get the set of keys pressed and checked for user input
    pressed_keys = pygame.key.get_pressed()

    # Update the player sprite based on the keypresses
    player.update(pressed_keys)

    enemies.update()

    # Fill the background
    screen.fill((0,0,0))

    #Draw the player at the center of the screen
    for entity in all_sprites:
        screen.blit(entity.surf, entity.rect)

    # Check for collisions
    if pygame.sprite.spritecollideany(player, enemies):
        #If so, then remove the player and stop the loop
        player.kill()
        running = False

    # Update the contents of the display to the screen
    pygame.display.flip()

    clock.tick(30)

#Done!
pygame.quit()