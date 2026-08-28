"""Tile class for match-3 game"""
import pygame
from game_config import *

class Tile:
    def __init__(self, x, y, tile_type):
        self.x = x  # Grid position
        self.y = y
        self.tile_type = tile_type
        self.special_type = SPECIAL_NONE
        self.is_falling = False
        self.fall_speed = 0
        self.animation_counter = 0
        self.scale = 1.0
        self.opacity = 255
        
    def get_pixel_pos(self):
        """Convert grid position to pixel position"""
        px = GRID_OFFSET_X + self.x * TILE_SIZE
        py = GRID_OFFSET_Y + self.y * TILE_SIZE
        return px, py
    
    def draw(self, surface):
        """Draw the tile on the surface"""
        if self.tile_type == TILE_EMPTY:
            return
        
        px, py = self.get_pixel_pos()
        
        # Apply scale for animations
        size = int(TILE_SIZE * self.scale)
        offset = (TILE_SIZE - size) // 2
        
        # Create surface for the tile with alpha
        tile_surface = pygame.Surface((TILE_SIZE, TILE_SIZE), pygame.SRCALPHA)
        
        # Draw main tile color
        color = TILE_COLORS.get(self.tile_type, (200, 200, 200))
        color_with_alpha = (*color, self.opacity)
        pygame.draw.rect(tile_surface, color_with_alpha, 
                        (offset, offset, size, size), border_radius=5)
        
        # Draw border
        border_color = (255, 255, 255, self.opacity) if self.scale > 1.0 else (50, 50, 50, self.opacity)
        pygame.draw.rect(tile_surface, border_color,
                        (offset, offset, size, size), 2, border_radius=5)
        
        # Draw special tile indicator
        if self.special_type == SPECIAL_BOMB:
            pygame.draw.circle(tile_surface, (100, 100, 100, self.opacity), 
                             (TILE_SIZE//2, TILE_SIZE//2), 8)
        elif self.special_type == SPECIAL_LINE:
            pygame.draw.line(tile_surface, (255, 255, 0, self.opacity),
                           (offset + 5, TILE_SIZE//2), 
                           (TILE_SIZE - offset - 5, TILE_SIZE//2), 3)
        elif self.special_type == SPECIAL_LIGHTNING:
            # Draw lightning bolt pattern
            points = [(TILE_SIZE//2 - 5, offset + 5),
                     (TILE_SIZE//2, TILE_SIZE//2),
                     (TILE_SIZE//2 + 5, TILE_SIZE - offset - 5)]
            pygame.draw.lines(tile_surface, (255, 200, 0, self.opacity), points, 2)
        elif self.special_type == SPECIAL_FIRE:
            pygame.draw.polygon(tile_surface, (255, 100, 0, self.opacity),
                              [(TILE_SIZE//2, offset + 5),
                               (TILE_SIZE - offset - 5, TILE_SIZE - offset - 5),
                               (offset + 5, TILE_SIZE - offset - 5)])
        
        surface.blit(tile_surface, (px, py))
    
    def update(self):
        """Update tile animation state"""
        self.animation_counter += 1
        
        # Bounce animation when matched
        if self.scale > 1.0:
            self.scale -= 0.05
            if self.scale < 1.0:
                self.scale = 1.0
    
    def mark_for_deletion(self):
        """Mark tile for deletion animation"""
        self.scale = 1.2
    
    def create_bomb(self):
        """Convert tile to bomb"""
        self.special_type = SPECIAL_BOMB
    
    def create_line_clear(self):
        """Convert tile to line clear"""
        self.special_type = SPECIAL_LINE
    
    def create_lightning(self):
        """Convert tile to lightning"""
        self.special_type = SPECIAL_LIGHTNING
    
    def create_fire(self):
        """Convert tile to fire"""
        self.special_type = SPECIAL_FIRE
    
    def copy(self):
        """Create a copy of this tile"""
        new_tile = Tile(self.x, self.y, self.tile_type)
        new_tile.special_type = self.special_type
        return new_tile
