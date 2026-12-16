# Importing Libraries
import pygame
# Importing Button class from Buttton
from Buttton import Button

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

#Load images for buttons
start_img = pygame.image.load("Assets/startbutton.png").convert_alpha()
quit_img = pygame.image.load("Assets/quitbutton.png").convert_alpha()

# Creating the button objects
start_button = Button(469, 350, start_img, 0.125)
quit_button = Button(469, 450, quit_img, 0.125)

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
    title = pygame.font.Font(talina, 100)
    
    # Blitting the start background
    screen.blit(background, (0,0))
    
    # Creating the title 
    text1 = title.render(("Chess     Gamb  t"),True, BLACK)
    
    # King piece as an "i"
    screen.blit(pygame.transform.scale(king, (50, 75)), (855,43))
    

    # Blitting the text

    screen.blit(text1, [100, 25])


    # Bltitting the buttons and checking if there pressed
    if start_button.draw_button(screen):
        import DifficultySelection
        done = True
    elif quit_button.draw_button(screen):
        done = True

    
    # Draws behind the screen and flips it over so the user sees
    pygame.display.flip()
    
    # Set the clock timer
    clock.tick(20)

# Close the tab
pygame.quit()
    
    
    