
"""
"_ _ _input()"
An app-like program where you can keep track of different songs and things you're reading/watching.
ICS3U
Yiming
History:
May 1, 2025: Program Creation
"""

# ============== Image Sources ==============
"""
Introduction screen, catagory screen, notes screen, yellow star, grey star: canva.com
"""
# ======================== IMPORTS & SETUP ========================
# allows access to the pygame library
import pygame

# Initializes pygame (necessary for any code)
pygame.init()

# Useful shortcut in pygame that allows you to write "action" instead of pygame."action"
from pygame.locals import (
    RLEACCEL,
    K_UP,
    K_DOWN,
    K_LEFT,
    K_RIGHT,
    K_ESCAPE,
    K_BACKSPACE,
    K_RETURN,
    KEYDOWN,
    QUIT,
    MOUSEBUTTONDOWN

)
pygame.display.set_caption("Notes App")


#CONSTANTS=====================================
#These constants will be used to represent the screen width and height, and adjust if necessary
SCREEN_WIDTH = 860
SCREEN_HEIGHT = 483
# Creates the screen that can be drawn on by all other elements
SCREEN = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))

#Font and colors
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
COLOUR_TYPING = pygame.Color('cadetblue3') #Got this from https://www.geeksforgeeks.org/how-to-create-a-text-input-box-with-pygame/
COLOUR_NORMAL = pygame.Color('lightskyblue3') #Got this from https://www.geeksforgeeks.org/how-to-create-a-text-input-box-with-pygame/
FONT = pygame.font.SysFont("Arial", 24) #Got this from the sample code from Buttons given the GUIs Websites doc
STAR_SIZE = 40

#---------------------CLASS---------------------
class Program:
    """
    Represents the full program
    Took from buttonClassMoreComplexExample.py from the GUIs Websites document provided
    Attributes:
        level (int)
    """
    def __init__(self, level):
        self.level = level
    def nextLevel(self):
        self.level += 1
    def setLevel(self, value):
        self.level = value

# Button class
class Button:
    """
    Took from buttonClassMoreComplexExample.py from the GUIs Websites document provided
    Allows creation of a button with text wrapping, varying colour, and custom font.
    """
    def __init__(self, x, y, width, height, buttonText='Button', onclickFunction=None, onePress=False, colourNormal='#2C9BC3', colourHover='#91C5D5', colourPressed='#333333', font=FONT):
        """
        Initializes button object
        Args:
            x (float): x coordinate
            y (float): y coordinate
            width (float): width of button
            height (float): height of button
            buttonText (str): text to be printed on button
            onclickFunction (function): function to call when button is pressed
            onePress (bool): True if function should be called as long as the button is held down
            colourNormal (color): 3-integer RGB code or text hex code for colour of button.
            colourHover (color): 3-integer RGB code or text hex code for colour of button when mouse hovers over it.
            colourPressed (color): 3-integer RGB code or text hex code for colour of button when pressed.
        """
        self.x = x
        self.y = y
        self.width = width
        self.height = height
        self.onclickFunction = onclickFunction
        self.onePress = onePress
        self.alreadyPressed = False
        self.font = font

        #Creates a dictionary of button colours
        self.fillColors = {
            'normal': colourNormal,
            'hover': colourHover,
            'pressed': colourPressed,
        }
        #Create the button surface using width/height dimensions
        self.buttonSurface = pygame.Surface((self.width, self.height))
        #Create the base rectangle for the button based on the coordinates and dimensions
        self.buttonRect = pygame.Rect(self.x, self.y, self.width, self.height)

        self.textSurface = self.font.render(buttonText, True, (20, 20, 20))

#         self.textList = []
#         splitText = buttonText.split('\n')
#         self.longestText = max(range(len(splitText)), key=lambda i: len(splitText[i]))
#         for line in splitText:
#             line = self.font.render(line, True, (20, 20, 20))
#             self.textList.append(line)
#         self.requiredHeight = len(splitText) * self.font.get_height()

    def process(self):
        """
        Checks for mouse collision and draws the button
        """
        #Retrieves the mouse position
        mousePos = pygame.mouse.get_pos()
        #Defaults the surface colour to normal
        self.buttonSurface.fill(self.fillColors['normal'])

        #Check if the mouse is colliding with the button
        if self.buttonRect.collidepoint(mousePos):
            #If yes, changes the colour to hover
            self.buttonSurface.fill(self.fillColors['hover'])
            #Checks if the left mouse button has been pressed
            if pygame.mouse.get_pressed(num_buttons=3)[0]:
                #Changes the colour to pressed
                self.buttonSurface.fill(self.fillColors['pressed'])
                 #Call the function if meant to be called while mouse button is held down
                if self.onePress:
                    if not self.alreadyPressed:
                        if self.onclickFunction:
                            self.onclickFunction()
                        self.alreadyPressed = True
                 #If only meant to be called once per click, call function if it hasn't been called and then set alreadyPressed to True so it isn't called a second time
                else:
                    if self.onclickFunction:
                        self.onclickFunction()
            #If the mouse button isn't pressed, set alreadyPressed to False
            else:
                self.alreadyPressed = False

        # Center the text horizontally and vertically
        text_rect = self.textSurface.get_rect(center=(self.width / 2, self.height / 2))
        self.buttonSurface.blit(self.textSurface, text_rect)

        SCREEN.blit(self.buttonSurface, self.buttonRect)
#         #Draws the text and button
#         tempHeight = 0  #temp variable for y-placement of text line on button
#         #For each line of text, blit to screen anc centers it horizontally and vertically
#         for line in self.textList:
#             self.buttonSurface.blit(line, [
#                 #Horizontal centering (self.buttonRect.width / 2 = middle of the button; self.textList[self.longestText].get_rect().width / 2 is how long the text is)
#                 self.buttonRect.width / 2 - self.textList[self.longestText].get_rect().width / 2,
#                 #Vertical centering
#                 self.buttonRect.height / 2 - self.requiredHeight / 2 + tempHeight
#             ])
#             tempHeight += self.font.get_height()
#         #Drawa button to screen
#         SCREEN.blit(self.buttonSurface, self.buttonRect)

#------------------FUNCTIONS-----------------------
#Creates and returns a dictionary that represnet a text box
def create_text_box(x, y, w, h): #I Asked my mom what would be the best way to modify the retangle and call upon it's individual components. She said a dictionary might work so I took that advice and looked back to the CodeHS dictionary and reserached more about it online.
    """
    Creates a dictionary that holds a text box with position, size, color, text, and its active state.
    Args:
        x (int): X-coordinate of the box.
        y (int): Y-coordinate of the box.
        w (int): Width of the box.
        h (int): Height of the box.
    Returns:
        dict: A dictionary containing the box's rect, color, text, and its active status.
    """
    text_box_properties = {
        'rect': pygame.Rect(x, y, w, h),
        'color': COLOUR_NORMAL,
        'text': '',
        'active': False
    }
    return text_box_properties

#For the notes screen
def interaction_box(box, event):
    """
    Handles the user interaction with a text box including activating it and user input.
    Args:
        box(dict): The text box dictionary
        event(pygame.Event): The current pygame event being processed.
    """
    #Checks if the mouse click is inside the box to activate or deactivate it
    #Asked ChatGPT for help on how to see if the click is within the coordniate parameters of teh rectangle and it provided line 194
    if event.type == MOUSEBUTTONDOWN:
        box['active'] = box['rect'].collidepoint(event.pos)
    #Got this from Geeks for Geeks on how to handle the typing into a box (https://www.geeksforgeeks.org/how-to-create-a-text-input-box-with-pygame/)
    if box['active'] and event.type == KEYDOWN:
        if event.key == K_BACKSPACE:
            # Removes the last character if backspace is pressed
            box['text'] = box['text'][:-1]
        elif event.key == K_RETURN:
            #Adds a new line is return key is pressed
            box['text'] += '\n'
        else:
            # Adds the typed character
            box['text'] += event.unicode #event.unicode is contains the Unicode character corresponding to the key the user just pressed.

#Asked ChatGPT for help with this function because I couldn't get the text to wrap around and it wrote it all for me. I had the logic thought out but didn't know what code to write.
#For the notes screen
def draw_wrapped_text(surface, text, rect, FONT, color):
    """
    Draws the wrapped text inside the rectangle.
    Args:
        surface (pygame.Surface): Surface to draw the text on.
        text (str): The text to draw.
        rect (pygame.Rect): Rectangular area to fit the text inside.
        FONT (pygame.font.Font): Font to used for teh text.
        color (tuple): Color of the text (constant).
    """
    #Creates a list for each line of wrapped text
    lines = []
    #Splits the user input into paragraphs using a new line
    for paragraph in text.split('\n'):
        #Splits the paragraph into individual words
        words = paragraph.split(' ')
        #Intilizaes an empty string to build a line of text
        line = ''
        for word in words:
            #Adds the next word to the current line with a space to test if it fits or not
            test_line = line + word + ' '
            #If it it fines within the rectangle's width
            if FONT.size(test_line)[0] <= rect.width - 10:
                #It will continue adding words to it
                line = test_line
            else:
                #If not, it will append the old line and start a new line
                lines.append(line.strip())
                #Starts the new line with the current word that did not fit the old line
                line = word + ' '
        #After looping through all the words, it will append the last line
        lines.append(line.strip())

    #Calculates how many lines fit in the rect
    max_lines = (rect.height - 10) // FONT.get_height()

    #Only draws up to the max number of lines that can fit
    visible_lines = lines[:max_lines]
    #Sets the starting vertical position
    y = rect.top + 5
    for line in visible_lines:
        #Renders the line and draws it on the surface
        surface.blit(FONT.render(line, True, color), (rect.left + 5, y))
        #sMove the y position down by the height of one line of text
        y += FONT.get_height()

#For the notes screen
def update_and_draw_box(box):
    """
    Updates the box color based on its active state and draws the box and text.
    Args:
        box(dict): The text box dictionary to update and draw.
    """
    #If is it pressed on, changes its colour to the typing colour, if not, changes it back
    if box['active']:
        box['color'] = COLOUR_TYPING
    else:
        box['color'] = COLOUR_NORMAL

    #Draws the box with its current color
    pygame.draw.rect(SCREEN, box['color'], box['rect'])

    # Same here, I asked ChatGPT and it provided the lines from 270 to 277 to help with the text-wrapping
    #If the box that is being pressed if teh notes box, it will call the wrapped_text_function to wrap the text around
    if box == notes_box:
        draw_wrapped_text(SCREEN, box['text'], box['rect'], FONT, WHITE)
    else:
        # For the other small boxes, just draw the text in one line
        text_surface = FONT.render(box['text'], True, WHITE)
        SCREEN.blit(text_surface, (box['rect'].x + 5, box['rect'].y + 1))

def clear_text_boxes():
    """
    Clears the text and deactivates all text boxes.
    """
    for box in text_boxes:
        box['text'] = ''
        box['active'] = False

# Sprite stars for the notes screen
def createStar_g(x_coor):
    """
    Creates and returns a star sprite positioned horizontally based on the given x coordinate.
    Args:
        x_coor(int): The new offset position x-coordinate
    Returns:
        star(sprite): A star sprite object.
    """
    star = pygame.sprite.Sprite()
    star.image = pygame.image.load('star_unpressed.png').convert()
    star.image.set_colorkey((255, 255, 255), RLEACCEL)
    star.rect = star.image.get_rect()
    #Positions the star horizontally based on the first star at 200 and as a new x_coordinate is passed, the new star will be located there
    star.rect.x = 200 + x_coor
    #Vertical position
    star.rect.bottom = 410
    return star


#For the catagory screen
def add_rectangle():
    """
    Adds a new category rectangle to the rectangles list if below max category count.
    """
    #Runs through how many are in the catagories list and if there are less rectangles than catagories, a new one will appear to hold the next catagory
    if len(rectangles) < len(categories):
        #The positions of each rectangle
        spacing = 60
        base_y = SCREEN_HEIGHT / 2 - 50
        new_y = base_y + len(rectangles) * spacing
        rect = pygame.Rect(SCREEN_WIDTH / 2 - 220, new_y, 450, 50)
        #Creates a dictionary with rect and corresponding category text
        rect_characteristics = {'rect': rect, 'text': categories[len(rectangles)]}  #Got this from https://www.geeksforgeeks.org/appending-a-dictionary-to-a-list-in-python/
        #Appends all the new characteristics to the rect_charaterics list
        rectangles.append(rect_characteristics)

# The different "levels"/screens
#Got this strutural inspiration from the sample Button code in GUIs Webites
def opening(opening_bg, program):
    """
    Displays the opening screen with a Continue button until the level changes.
    Args:
        opening_bg(image): background image
        program(Game): The game state object controlling levels.
    """
    #Creates the criterias for the button
    button = Button(700, 400, 120, 50, "Continue", onclickFunction=program.nextLevel)
    #While the programs "level" is 0 (so the opening)
    while program.level == 0:
        #Lets the user exit the game at any point
        for event in pygame.event.get():
            if event.type == QUIT or (event.type == KEYDOWN and event.key == K_ESCAPE):
                program.setLevel(-1)
        #Displays the background starting at the left hand corner (0,0) and flips it
        SCREEN.blit(opening_bg, (0, 0))
        #Processes instructions button (checks if there has been a click + draws button)
        button.process()
        pygame.display.flip()

def add_catagory(catagory_bg, program):
    """
    Displays category screen with option to add categories and navigate to notes screen.
    Args:
        catagory_bg(image): background image
        program(Game): The game state object controlling levels.
    """
    #Creates the criterias for the button
    add_button = Button(SCREEN_WIDTH / 2 + 150, SCREEN_HEIGHT / 2 - 120, 40, 40, "+", onclickFunction=add_rectangle, onePress=True)
    #While the programs "level" is 1 (so the catagory screen)
    while program.level == 1:
        #Lets the user exit the game at any point
        for event in pygame.event.get():
            if event.type == QUIT or (event.type == KEYDOWN and event.key == K_ESCAPE):
                program.setLevel(-1)
            elif event.type == MOUSEBUTTONDOWN:
                #Checks if any category box was clicked, looping through the rectangles list
                for box in rectangles:
                    #If yes, it goes to the notes screen
                    if box['rect'].collidepoint(event.pos):
                        program.setLevel(2)
        #Draws the background for the category screen
        SCREEN.blit(catagory_bg, (0, 0))

        #Loops through the rectangle list and draws each category rectangle on screen
        for box in rectangles:
            #Draws the rectangle
            pygame.draw.rect(SCREEN, WHITE, box['rect']) #box['rect'] is the rectangle’s shape and position (x, y, width, height) that comes from the dictionary of each box)
            #Draws the text for the category inside the rectangle
            SCREEN.blit(FONT.render(box['text'], True, BLACK), (box['rect'].x + 10, box['rect'].y + 10)) #(box['rect'].x + 10, box['rect'].y + 10) is the position of the text in relation to the box

        #Processes add button (checks if there has been a click + draws button)
        add_button.process()
        pygame.display.flip()


def notes_screen(note_bg, program):
    """
    Displays the notes screen with text boxes, star rating, and back button.
    Args:
        note_bg(image): Background image
        program(Game): The game state object controlling levels.
    """
    #Calls the the catagory screen when the button is pressed. onclickFunction=lambda: program.setLevel(1) means that it will only call this if the button is clicked.
    back_button = Button(700, 20, 120, 40, "Go Back", onclickFunction=lambda: (clear_text_boxes(), program.setLevel(1)), onePress=True) #Originally had "onclickFunction = add_catagory(catagory_bg, program)" but it didn't work so I asked ChatGPT for help and it provided onclickFunction=lambda: program.setLevel(1)
    #While the programs "level" is 2 (so the notes screen)
    while program.level == 2:
        #Draws the background for the category screen
        SCREEN.blit(note_bg, (0, 0))
        #Lets the user exit the game at any point
        for event in pygame.event.get():
            if event.type == QUIT:
                program.setLevel(-1)
            elif event.type == KEYDOWN and event.key == K_ESCAPE:
                program.setLevel(1)
            elif event.type == MOUSEBUTTONDOWN:
                #Loops through all star sprites
                for star in star_group:
                    #If the mouse clicks the star, it will turn into the yellow star
                    if star.rect.collidepoint(event.pos):
                        star.image = pygame.image.load('star_y.png').convert()
                        star.image.set_colorkey((255, 255, 255), RLEACCEL)
            #Loops through all text boxes and passes the current event (calls the interaction_box function, allowing it to be modified (typed inside))
            for box in text_boxes:
                interaction_box(box, event)

        #Updates the appearance of each text box (calls teh update_and_draw_box(box) function)
        for box in text_boxes:
            update_and_draw_box(box)
        #Processes go back button (checks if there has been a click + draws button)
        back_button.process()
        star_group.draw(SCREEN)
        pygame.display.flip()

#---------------MAIN----------------------
#The background images
opening_bg = pygame.image.load("intro_screen.png").convert()
opening_bg = pygame.transform.scale(opening_bg, (SCREEN_WIDTH, SCREEN_HEIGHT))
catagory_bg = pygame.image.load("cat_bg.png").convert()
catagory_bg = pygame.transform.scale(catagory_bg, (SCREEN_WIDTH, SCREEN_HEIGHT))
note_bg = pygame.image.load("notes_bg.png").convert()
note_bg = pygame.transform.scale(note_bg, (SCREEN_WIDTH, SCREEN_HEIGHT))

#The dimensions of the text boxes
notes_box = create_text_box(455, 160, 285, 300)
artist_box = create_text_box(190, 170, 200, 32)
genre_box = create_text_box(190, 220, 200, 32)
link_box = create_text_box(190, 275, 200, 32)
#Stores them in a list
text_boxes = [notes_box, artist_box, genre_box, link_box]

#create a group for the star sprites
star_group = pygame.sprite.Group()
#Since its normally out fo 5 star ratings, it loops through 5 times and calls the createStar_g function to draw them
for i in range(5):
    #passes the x-coordinate to be the star size* how many of them have already been created
    star_group.add(createStar_g(STAR_SIZE * i))

#Creates categories and rectangles list
categories = ["Manhwa", "Webtoon", "Anime", "Manga", "Songs"]
rectangles = []

#Starts with the program being 0
program = Program(0)
running = True
#Used the method we did for the adventure game, where there was one main while loop that constrolled the "levels" can called the function related needed
while running:
    if program.level == 0:
        opening(opening_bg, program)
    elif program.level == 1:
        add_catagory(catagory_bg, program)
    elif program.level == 2:
        notes_screen(note_bg, program)
    elif program.level == -1:
        running = False

pygame.quit()
