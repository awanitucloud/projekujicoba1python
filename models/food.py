import pygame
import random
import os
from config.enums import Theme, FoodType

class Food:
    def __init__(self, theme, block_size=20):
        self.block_size = block_size
        self.theme = theme
        
        # --- PERUBAHAN UKURAN ---
        self.size = 2 # Ukuran 2x2 (sama seperti Obstacle)
        self.image_size = self.block_size * self.size # Total ukuran gambar (40x40)
        self.positions = [] # Akan berisi 4 posisi
        # ------------------------
        
        self.type = FoodType.FRUIT
        self.image = None
        
        self.randomize_position_safe(800, 600)  
    
    def randomize_type(self):
        # Fungsi ini tidak berubah
        return random.choices(
            [FoodType.FRUIT, FoodType.MEAT, FoodType.POISON],
            weights=[50, 30, 20],
            k=1
        )[0]
    
    def _load_image(self, food_type):
        """Fungsi internal untuk memuat gambar makanan berdasarkan FoodType."""
        base_path = "assets"
        
        # Tentukan nama file gambar berdasarkan tipenya
        if food_type == FoodType.FRUIT:
            img_name = "fruit.png"
        elif food_type == FoodType.MEAT:
            img_name = "meat.png"
        elif food_type == FoodType.POISON:
            img_name = "poison.png"
        
        img_path = os.path.join(base_path, img_name)
        
        try:
            image = pygame.image.load(img_path).convert_alpha()
            # PERUBAHAN UKURAN: Scale ke 2x2 (self.image_size)
            image = pygame.transform.scale(image, (self.image_size, self.image_size))
        except pygame.error:
            print(f"⚠️ Gambar makanan tidak ditemukan di: {img_path}. Menggunakan placeholder 2x2.")
            image = pygame.Surface((self.image_size, self.image_size))
            if food_type == FoodType.FRUIT: color = (255, 0, 0)
            elif food_type == FoodType.MEAT: color = (139, 69, 19)
            else: color = (128, 0, 128)
            image.fill(color)
        
        return image
    
    def randomize_position_safe(self, screen_width, screen_height):
        # Update type makanan
        self.type = self.randomize_type()
        
        # Muat gambar yang sesuai dengan tipe baru
        self.image = self._load_image(self.type)
        
        # Area terlarang untuk makanan di kiri atas (tempat stats ditampilkan)
        forbidden_left_x_end = 220 
        forbidden_top_y_end = 160 

        # PERUBAHAN UKURAN: Pastikan 2x2 tidak keluar layar
        x_grid_max = (screen_width - self.image_size) // self.block_size
        y_grid_max = (screen_height - self.image_size) // self.block_size

        x = random.randint(0, x_grid_max) * self.block_size
        y = random.randint(0, y_grid_max) * self.block_size
        
        # Pastikan tidak di area terlarang untuk UI
        while (x < forbidden_left_x_end and y < forbidden_top_y_end):
            x = random.randint(0, x_grid_max) * self.block_size
            y = random.randint(0, y_grid_max) * self.block_size
        
        # KEMBALIKAN: Mengisi self.positions (4 kotak)
        self.positions.clear()
        for i in range(self.size):
            for j in range(self.size):
                pos_x = x + (i * self.block_size)
                pos_y = y + (j * self.block_size)
                self.positions.append((pos_x, pos_y))
    
    def draw(self, surface):
        # Gambar di posisi top-left
        if self.image and self.positions:
            surface.blit(self.image, self.positions[0])