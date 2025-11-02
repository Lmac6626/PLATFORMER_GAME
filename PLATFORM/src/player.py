import pygame
import os
import math

class Player:

    # Initialise the player class
    def __init__(self,x,y,speed,screen_width,screen_height):
        
        self.screen_width = screen_width
        self.screen_height = screen_height
        self.x = x
        self.previous_x = self.x   # To handle flipping of images horizontally when moving left/right
        self.y = y
        self.speed = speed
        self.width = 30
        self.height = 90
        self.lives = 3 # Number of lives before GAME OVER
        self.you_won = False  # Flag to track if player has WON
        self.music_changed = False    # Only changes music once when player dies or wins


        # Load Player Images - removed hardcoding of image paths to allow for other users to run

        project_directory = os.path.dirname(os.path.dirname(__file__))
        assets_folder = os.path.join(project_directory, "assets")

        self.walking_images = []
        self.walking_image_paths = [
            os.path.join(assets_folder,"images","player","player_walk1.png"),
            os.path.join(assets_folder,"images","player","player_walk2.png")
        ]
        self.jumping_image = os.path.join(assets_folder,"images","player","player_jump.png")
        self.you_won_image = pygame.image.load(os.path.join(assets_folder,"images","player","player_cheer1.png"))


        # Load the walking images and handle errors
        for path in self.walking_image_paths:
            if os.path.exists(path):
                self.walking_images.append(pygame.image.load(path))
            else:
                print(f"Error: {path} not found")

        # Load the jumping image and handle errors
        if os.path.exists(self.jumping_image):
            self.jumping_image = pygame.image.load(self.jumping_image)
        else:
            print(f"Error: {self.jumping_image} not found")
        

        # Start with frame in walking direction
        self.current_frame = 0

        # Assign gravity variables
        self.jump_velocity = -15
        self.min_gravity = 0.5    # Alternates between
        self.max_gravity = 1.2    # both values to create oscillating gravity effect
        self.velocity_y = self.min_gravity  # Initilises vertical velocity
        self.ground_y = y - 68      # Adjusted to make player look like his feet are exactly on the ground
        self.is_jumping = False
        self.on_ground = False 
        self.life_lost = False      # Flag to allow red flash when life lost

        # Initialise time for gravity oscillation
        self.time = 0


    def move(self,keys):

        # Define movements when keys are pressed

        if keys[pygame.K_RIGHT]:
            self.x += self.speed
            self.current_frame = (self.current_frame+1) % len(self.walking_images)  # Oscillates between walking images to animate the walking and make it look smooth-ish

        if keys[pygame.K_LEFT]:
            self.x -= self.speed
            self.current_frame = (self.current_frame+1) % len(self.walking_images)

        if keys[pygame.K_SPACE] and self.on_ground:  # Handles when player is in the air to not allow infinite jumping
            self.velocity_y = self.jump_velocity
            self.is_jumping = True
            self.on_ground = False
        
        # SCREEN WRAPPING to allow for interesting player dynamics
        if self.x > self.screen_width:
            self.x = - self.width
        elif self.x < -self.width:
            self.x = self.screen_width

    
    def update(self,level):

        # Do not update the player movement if they win the game
        if self.you_won:
            return
        
        # Cycle through gravity values
        self.time += 0.01
        self.gravity = self.min_gravity + (self.max_gravity - self.min_gravity) * ((math.sin(self.time + 1)/2) + 0.5)  # Generates the oscillating gravity between min_gravity & max_gravity

        # Predict next y position for collision detection
        next_y = self.y + self.velocity_y 

        # Flag to track collision with tiles or ground
        self.on_ground = False

        collision_offset = -6 # To make player look like he's standing on top of platforms and not in

        # Store y-velocity before update to check for hard collision where player loses life
        impact_vel = self.velocity_y
        
        for tile in level.tiles:

            if self.x + self.width > tile.x and self.x < tile.x + tile.width:  # check if player x-val is within tile

                if self.y + self.height - collision_offset <= tile.y and next_y + self.height - collision_offset >= tile.y:  # check if player y-val is before tile now and nex-val is after tile
                    
                    if impact_vel > 20: # Threshold for losing a life (high fall -> large impact vel)
                        self.lives -= 1
                        self.life_lost = True

                        #if self.lives <= 0:
                            #GAME_OVER = True


                    self.on_ground = True
                    self.velocity_y = 0
                    self.y = tile.y - self.height + collision_offset # Snaps player y-val to tile
                    self.is_jumping = False
                    break
        else:
            self.y = next_y
            self.velocity_y += self.gravity

        # Collision detection for goal tile sets you_won = TRUE
        for tile in level.tiles:
            if tile.tile_type == 2:
                if self.x + self.width > tile.x and self.x < tile.x + tile.width: 
                    if self.y + self.height  - collision_offset> tile.y and self.y < tile.y + tile.height:
                        self.you_won = True




        # Stop falling when ground hits feet
        if self.y >= self.ground_y:
            self.y = self.ground_y
            self.is_jumping = False
            self.on_ground = True
        


    def draw(self, screen):

        #Draw current frame on screen
        if self.you_won == True:
            screen.blit(self.you_won_image, (self.x,self.y))

        else:
            if self.is_jumping:

                # Flips image if moving to left and right respectively
                if self.x < self.previous_x:
                    flipped_jump = pygame.transform.flip(self.jumping_image,True,False)
                    screen.blit(flipped_jump, (self.x,self.y))
                else:
                    screen.blit(self.jumping_image, (self.x,self.y))
            else:

                # self.current_frame osciallates between the two walking images to produce animation
                if self.x < self.previous_x:
                    flipped_walk = pygame.transform.flip(self.walking_images[self.current_frame],True,False)
                    screen.blit(flipped_walk, (self.x,self.y))
                else:
                    screen.blit(self.walking_images[self.current_frame], (self.x, self.y))

        
            
        
        self.previous_x = self.x  # Used in draw() to handle if moving left / right
