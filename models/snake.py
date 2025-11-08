import pygame
from config.enums import SnakeType

class Snake:
    def __init__(self, snake_type, block_size=20):
        self.positions = [(100, 100), (80, 100), (60, 100)]
        self.direction = "RIGHT"
        self.change_to = self.direction
        self.block_size = block_size
        self.snake_type = snake_type
        
        # Warna dan texture berdasarkan jenis ular
        if snake_type == SnakeType.DESERT:
            self.body_color = (210, 180, 140)
            self.detail_color = (160, 120, 80)
            self.eye_color = (255, 255, 255)
            self.pupil_color = (0, 0, 0)
        else: # FOREST
            # --- PERUBAHAN WARNA ULAR HUTAN ---
            self.body_color = (0, 200, 0)       # Hijau Terang (Agar terlihat jelas)
            self.detail_color = (0, 100, 0)     # Hijau Tua (Untuk detail)
            self.eye_color = (255, 255, 200)
            self.pupil_color = (0, 0, 0)
            # ----------------------------------
    
    def change_direction(self, direction):
        if direction == "RIGHT" and not self.direction == "LEFT": self.direction = "RIGHT"
        if direction == "LEFT" and not self.direction == "RIGHT": self.direction = "LEFT"
        if direction == "UP" and not self.direction == "DOWN": self.direction = "UP"
        if direction == "DOWN" and not self.direction == "UP": self.direction = "DOWN"
    
    def move(self, screen_width, screen_height, block_size):
        self.change_direction(self.change_to)
        head_x, head_y = self.positions[0]
        
        if self.direction == "RIGHT": head_x += block_size
        if self.direction == "LEFT": head_x -= block_size
        if self.direction == "UP": head_y -= block_size
        if self.direction == "DOWN": head_y += block_size
        
        if head_x >= screen_width: head_x = 0
        elif head_x < 0: head_x = screen_width - block_size
        if head_y >= screen_height: head_y = 0
        elif head_y < 0: head_y = screen_height - block_size
        
        self.positions.insert(0, (head_x, head_y))
        return (head_x, head_y)
    
    def trim_tail(self): self.positions.pop()
    
    def check_collision(self):
        head_x, head_y = self.positions[0]
        for position in self.positions[1:]:
            if head_x == position[0] and head_y == position[1]: return True
        return False
    
    def draw(self, surface):
        for i, (x, y) in enumerate(self.positions):
            pygame.draw.rect(surface, self.body_color, pygame.Rect(x, y, self.block_size, self.block_size))
            if i % 2 == 0:
                pygame.draw.rect(surface, self.detail_color, pygame.Rect(x + 4, y + 4, self.block_size - 8, self.block_size - 8), 1)
            pygame.draw.rect(surface, self.detail_color, pygame.Rect(x, y, self.block_size, self.block_size), 1)
        self.draw_head(surface, self.positions[0])
    
    def draw_head(self, surface, head_pos):
        x, y = head_pos
        pygame.draw.rect(surface, self.body_color, pygame.Rect(x, y, self.block_size, self.block_size))
        pygame.draw.rect(surface, self.detail_color, pygame.Rect(x, y, self.block_size, self.block_size), 2)
        eye_size = 4; pupil_size = 2
        
        if self.direction == "RIGHT": right_eye_x = x + self.block_size - 8; eye_y = y + 6
        elif self.direction == "LEFT": right_eye_x = x + 4; eye_y = y + 6
        elif self.direction == "UP": eye_x = x + 6; eye_y = y + 4
        elif self.direction == "DOWN": eye_x = x + 6; eye_y = y + self.block_size - 8

        if self.direction in ["RIGHT", "LEFT"]: 
            eye_x_pos = right_eye_x if self.direction == "RIGHT" else x + 4
            pygame.draw.rect(surface, self.eye_color, pygame.Rect(eye_x_pos, eye_y, eye_size, eye_size))
            pygame.draw.rect(surface, self.pupil_color, pygame.Rect(eye_x_pos + 1, eye_y + 1, pupil_size, pupil_size))
        elif self.direction in ["UP", "DOWN"]: 
            eye_y_pos = y + 4 if self.direction == "UP" else y + self.block_size - 8
            pygame.draw.rect(surface, self.eye_color, pygame.Rect(eye_x, eye_y_pos, eye_size, eye_size))
            pygame.draw.rect(surface, self.pupil_color, pygame.Rect(eye_x + 1, eye_y_pos + 1, pupil_size, pupil_size))

        mouth_y = y + self.block_size - 5
        if self.direction in ["RIGHT", "LEFT"]: mouth_y = y + self.block_size // 2
        
        if self.direction == "RIGHT": pygame.draw.line(surface, self.detail_color, (x + self.block_size - 2, mouth_y), (x + self.block_size + 2, mouth_y), 1)
        elif self.direction == "LEFT": pygame.draw.line(surface, self.detail_color, (x - 2, mouth_y), (x + 2, mouth_y), 1)
        elif self.direction == "UP": pygame.draw.line(surface, self.detail_color, (x + self.block_size // 2, y - 2), (x + self.block_size // 2, y + 2), 1)
        elif self.direction == "DOWN": pygame.draw.line(surface, self.detail_color, (x + self.block_size // 2, y + self.block_size - 2), (x + self.block_size // 2, y + self.block_size + 2), 1)