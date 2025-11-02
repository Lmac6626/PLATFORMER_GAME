# Import required packages
import pygame
from player import Player
from level import Level
import os

project_directory = os.path.dirname(os.path.dirname(__file__))
assets_folder = os.path.join(project_directory, "assets")

# Initialise Pygame
pygame.init()

# Define starting screen + instructions
def start_screen(screen,width,height):
    
    # black background
    screen.fill((0,0,0))

    # Start playing music as soon as program opens
    pygame.mixer.init()
    pygame.mixer.music.load(os.path.join(assets_folder,"sounds","music","atmos.mp3"))
    pygame.mixer.music.play(-1)

    # Title + instructions
    title_font = pygame.font.SysFont("Arial",80,bold=True)
    instructions = pygame.font.SysFont("Arial",40,bold=False)
    instructions_2 = pygame.font.SysFont("Arial",40,bold=False)

    title_surf = title_font.render("WELCOME TO THE PLATFORM!!", True, (255,255,00))
    instructions_surf = instructions.render("Use Arrow Keys to move & SPACE to jump",True,(255,255,255))
    instructions_2_surf = instructions_2.render("Seems like there's something fishy with the gravity here... Gotta grab that coin!",True,(255,255,255))

    title_rect = title_surf.get_rect(center = (width//2,height//2 - 50))
    instructions_rect = instructions_surf.get_rect(center = (width//2, height//2 + 50))
    instructions_2_rect = instructions_2_surf.get_rect(center = (width//2, height//2 + 100))


    # Show for 10 seconds or until clicked
    ticks = pygame.time.get_ticks()
    waiting = True
    while waiting:

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                exit()
        
        # Draw text to screen
        screen.blit(title_surf, title_rect)
        screen.blit(instructions_surf,instructions_rect)
        screen.blit(instructions_2_surf,instructions_2_rect)
        pygame.display.flip()
        
        secs = (pygame.time.get_ticks() - ticks) / 1000  # Converts ms to secs
        if secs >= 10:
            waiting = False
        
        if event.type == pygame.KEYDOWN:
            waiting = False



# Initialise flash timer for when a life is lost + Game Over flag
GAME_OVER = False
flash_timer = 0



# Setup screen
WIDTH, HEIGHT = 1344, 900
screen = pygame.display.set_mode((WIDTH,HEIGHT))
pygame.display.set_caption("WELCOME TO THE PLATFORM")


# Define layout of map as level_map - map is reversed so I can see it here as would be displayed on screen
level_map = list(reversed([
    [0]*4 + [0]*3 + [0]*4 + [0] + [0]*4 + [0] + [2],
    [0]*21,
    [0]*4 + [1]*3 + [0]*4 + [1] + [0]*4 + [1]*2,
    [0]*21,
    [0] + [1] + [0]*19,
    [0]*21,
    [0]*8 + [1]*2 + [0]*3 +[1] + [0]*3 + [1]*2 + [1],
    [0]*21,
    [0]*4 + [1]*2 + [0]*15,
    [0]*2 + [1]*2 + [0]*17,
    [0]*21,
    [1]*21
]))


# Player setup
player = Player(WIDTH // 2, HEIGHT - 100, 5,WIDTH,HEIGHT)  # generates instance of a player

#Level setup
level = Level(level_map,WIDTH,HEIGHT)   # generates instance of level

# Clock for FPS
clock = pygame.time.Clock()


# Load starting screen
start_screen(screen, WIDTH, HEIGHT)


## MAIN GAME LOOP ##

running = True

while running:

    clock.tick(60) # 60 fps

    # Event handling
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    # Check if GAME is OVER!!
    if player.lives <= 0:
        GAME_OVER = True
        screen.fill((0,0,0))
        text = pygame.font.Font(None,150)
        text_OVER = text.render("GAME OVER!!",True,(255,0,0))
        text_pos = text_OVER.get_rect(center = (WIDTH // 2, HEIGHT // 2))
        screen.blit(text_OVER,text_pos)

        #if player.music_changed == False:  # Ensures music is only changed one and doesn't restart each loop
            #pygame.mixer.music.stop()
            #pygame.mixer.music.load(os.path.join(assets_folder,"sounds","music","flow_at_night.mp3"))
            #pygame.mixer.music.play(-1)
            #player.music_changed = True

        pygame.display.flip()

        # Don't close window straight away
        pygame.time.wait(20000)
        running = False
        continue

    # Player movement & updating based on collision detection + gravity
    keys = pygame.key.get_pressed()
    player.move(keys)
    player.update(level)

    # If life is lost flash screen red for a short time
    if player.life_lost == True:
        flash_timer = 20
        player.life_lost = False

    if flash_timer >= 0:
        screen.fill((255,0,0))
        flash_timer -= 1
    else:
        # Change background with gravity
        gravity_num = (player.gravity - player.min_gravity) / (player.max_gravity - player.min_gravity)  # Cycles through values to be inputted in screen.fill()
        #print(gravity_num)
        r = max(0,min(255, int(abs(gravity_num)*255)))
        g = max(0,min(255,int((1-abs(gravity_num))*255)))
        b = 128

        # Clear Screen
        screen.fill((r,g,b)) # black background

    # Draw level to screen 
    level.draw(screen)

    # Draw player to screen
    player.draw(screen)

    # Display lives on top left of screen
    font = pygame.font.Font(None,36)
    lives_left = font.render(f"Lives Remaining: {player.lives}",True,(255,255,0))
    screen.blit(lives_left,(20,20))

    # DO if PLAYER WINS

    if player.you_won:
        
        #if player.music_changed == False:
            # Load winner music
            #pygame.mixer.music.stop()
           # pygame.mixer.music.load(os.path.join(assets_folder,"sounds","music","GrimeTime.mp3"))
            #pygame.mixer.music.play(-1)
           # player.music_changed = True


        font = pygame.font.SysFont("Arial",150,bold=True)
        text_surf = font.render("WE GOT A WINNER!!",True, (0,0,0))
        text_cent = text_surf.get_rect(center = (WIDTH // 2, HEIGHT // 2))
        screen.blit(text_surf,text_cent)

        player.x -= 10  # Moves player left in a loop after winning as a celebration animation

        

        

    # Update screen 
    pygame.display.flip()


pygame.quit()



