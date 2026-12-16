# Importing Libraries
import pygame
# Importing Button class from Buttton 
from Buttton import Button


# Initialising Pygame Library
pygame.init()

# Defining Colours
BLACK = (0,0,0)
WHITE = (255,255,255)
RED = (255, 0, 0)
GREEN = (0, 255, 0)
BLUE = (0, 0, 255)
YELLOW = (255, 255, 0)
CYAN = (0, 255, 255)
MAGENTA = (255, 0, 255)


# Setting up screen variables
WIDTH = 1000
HEIGHT = 600
screensize = [WIDTH,HEIGHT]
screen = pygame.display.set_mode(screensize)

# Declaring the locations
talina = "Assets/Talina.otf"
background = pygame.image.load("Assets/difficultybackground.png").convert_alpha()

#Font file names
title = pygame.font.Font(talina, 50)
button_font = pygame.font.Font(talina, 25)

# Setting the window caption
pygame.display.set_caption("Difficulty Selection Screen")

# Clock setup
clock = pygame.time.Clock()

# Buttons

easy = Button(75, 150, text="Easy", font=button_font, text_colour=RED)
medium = Button(75, 250, text="Medium", font=button_font, text_colour=RED)
hard = Button(75, 350, text="Hard", font=button_font, text_colour=RED)
extreme = Button(75, 450, text="Extreme", font=button_font, text_colour=RED)

# Program loop
done = False
while done == False:
    # All events
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            done = True
    
    # Draw onto the screen
    screen.fill(WHITE)
    
    
    # Setting up the font
    font = pygame.font.Font(None, 25)
    talina_font = pygame.font.Font(talina, 25)
    
    # Blitting the start background
    screen.blit(background, (0, 0))
    
    # Creating the title
    text1 = title.render(("Difficulty Selection"),True, BLACK)
    
    # Blitting the title
    screen.blit(text1, [5, 25])
    
    # Bltitting the buttons and checking if there pressed
    if easy.draw_button(screen):
        difficulty = easy
    if medium.draw_button(screen):
        difficulty = medium
    if hard.draw_button(screen):
        difficulty = hard
    if extreme.draw_button(screen):
        difficulty = extreme
    
    # Draws behind the screen and flips it over so the user sees
    pygame.display.flip()
    
    # Set the clock timer
    clock.tick(20)

# Close the tab
pygame.quit()
    
    
    
