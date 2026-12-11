# Importing Libraries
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

# Declaring the locations
talina = "Assets/Talina.otf"

background = pygame.image.load("Assets/difficultybackground.png").convert_alpha()


# Setting the window caption
pygame.display.set_caption("Difficulty Selection Screen")

# Clock setup
clock = pygame.time.Clock()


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
    title = pygame.font.Font(talina, 50)
    
    # Blitting the start background
    screen.blit(background, (0, 0))
    
    # Creating the title
    text1 = title.render(("Difficulty Selection"),True, BLACK)
    
    # Blitting the title
    screen.blit(text1, [5, 25])


    
    # Draws behind the screen and flips it over so the user sees
    pygame.display.flip()
    
    # Set the clock timer
    clock.tick(20)

# Close the tab
pygame.quit()
    
    
    
