import pygame
import os


class Tile:

    # Initialise Tile attributes
    def __init__(self,x,y,width,height,image=None,tile_type=1):
    
        self.x = x
        self.y = y
        self.width = width
        self.height = height
        self.tile_type = tile_type
        self.image = image

    # Draw Tile object 
    def draw(self,screen):

        screen.blit(self.image, (self.x,self.y))
        
       

class Level:

    # Initialise map level
    def __init__(self,level_map,width,height):

        self.level_map = level_map
        self.screen_width = width
        self.screen_height = height
        self.tiles = []

        # Allow images to be loaded onto another laptop, removed hardcoding of image paths

        project_directory = os.path.dirname(os.path.dirname(__file__))
        assets_folder = os.path.join(project_directory, "assets")

        self.platform_image = pygame.image.load(os.path.join(assets_folder,"images","tiles","block_planks.png"))
        self.goal_image = pygame.image.load(os.path.join(assets_folder,"images","tiles","coin_gold.png"))

        # Tile Size
        self.tile_width = 64
        self.tile_height = 64


        self.ground_y_offset = height - self.tile_height  # Sets y_offset to be at the top of the ground tiles
    
    
        self.create_level()
    
    
    def create_level(self):

        #Create map out of tile layout defined by map level 
        for row in range(len(self.level_map)):
            for col in range(len(self.level_map[row])):
                
                # Assigns tyle_type 1 to platforms and tyle_type 2 for the goal tile
                tile_type = self.level_map[row][col]

                # If it is 1 in level_map then assign tile x,y positions and call Tile() function to initialise the tile and draw to screen
                if tile_type == 1:
                    tile_x = col*self.tile_width
                    tile_y = self.ground_y_offset - (row * self.tile_height)
                    tile = Tile(tile_x,tile_y,self.tile_width,self.tile_height,self.platform_image)
                    self.tiles.append(tile)

                # Similarly for tile type == 2, have to explicitly assign tile_type = 2 to trigger goal when collision detected
                elif tile_type == 2:
                    tile_x = col*self.tile_width
                    tile_y = self.ground_y_offset - (row * self.tile_height)
                    tile = Tile(tile_x,tile_y,self.tile_width,self.tile_height,self.goal_image, tile_type=2)
                    self.tiles.append(tile)
                    
    
    def draw(self,screen):

        # Draw the tiles on the screen
        for tile in self.tiles:
            tile.draw(screen)
