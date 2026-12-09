# Importing Libraries
from turtle import width

import pygame

# Initialising Pygame Library
pygame.init()

# Defining Colours
BLACK = (0,0,0)
WHITE = (255,255,255)

# Setting up screen variables
WIDTH = 1000
HEIGHT = 600
screensize = [WIDTH,HEIGHT]
screen = pygame.display.set_mode(screensize)

# Declaring the font location

talina = "Assets/Talina.otf"
king = pygame.image.load("Assets/chessking.png").convert_alpha()
background = pygame.image.load("Assets/startbackground.png").convert_alpha()

# Setting the window caption
pygame.display.set_caption("Start Screen")

# Clock setup
clock = pygame.time.Clock()

#Button class
class Button():
    def __init__(self, x, y, image, scale):
        width = image.get_width()
        height = image.get_height()
        self.image = pygame.transform.scale(image, (int(width * scale), int(height * scale)))
        self.rect = self.image.get_rect()
        self.rect.topleft = (x, y)
        self.clicked = False

    def draw_button(self, surface):
        action = False
        pos = pygame.mouse.get_pos()

        if self.rect.collidepoint(pos):
            if pygame.mouse.get_pressed()[0] == 1 and self.clicked == False:
                self.clicked = True
                action = True

            if pygame.mouse.get_pressed()[0] == 0:
                self.clicked = False

        surface.blit(self.image, (self.rect.x, self.rect.y))

#Load images for buttons
#start_img = pygame.image.load("Assets/startbutton.png").convert_alpha()
#quit_img = pygame.image.load("Assets/quitbutton.png").convert_alpha()

# Creating the button objects
#start_button = Button(500, 350, start_img, 0.5)
#quit_button = Button(500, 400, quit_img, 0.5)

# Program loop
done = False
while done == False:
    # All events
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            done = True
    
    # Draw onto the screen
    screen.fill(WHITE)
    
    # Setting up mouse position variable
    mospos = pygame.mouse.get_pos()
    
    # Setting up the font
    font = pygame.font.Font(None, 25)
    title = pygame.font.Font(talina, 100)
    text = font.render(str(mospos), True, BLACK)
    
    # Blitting the start background
    screen.blit(background, (0,0))
    
    # Creating the title 
    text1 = title.render(("Chess     Gamb  t"),True, BLACK)
    
    # King piece as an "i"
    screen.blit(pygame.transform.scale(king, (50, 75)), (855,43))
    

    # Blitting the text

    screen.blit(text, [250, 500])
    screen.blit(text1, [100, 25])

    
    # Draws behind the screen and flips it over so the user sees
    pygame.display.flip()
    
    # Set the clock timer
    clock.tick(20)

# Close the tab
pygame.quit()
    
    
    