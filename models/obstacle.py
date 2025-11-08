import pygame
import random
import os
from config.enums import Theme

class Obstacle:
    def __init__(self, theme, block_size=20):
        self.block_size = block_size
        self.theme = theme
        
        # --- PERUBAHAN UKURAN ---
        self.size = 2  # Ukuran rintangan (2x2 grid)
        self.image_size = self.block_size * self.size # Total ukuran gambar (40x40)
        
        # Rintangan sekarang memiliki BEBERAPA posisi
        self.positions = [] 
        
        self.image = self._load_image(theme)
        self.randomize_position(800, 600) # Inisialisasi posisi awal

    def _load_image(self, theme):
        """Memuat gambar halangan berdasarkan tema dan ukuran."""
        base_path = "assets"
        
        if theme == Theme.DESERT:
            img_name = "batu.png"
        else: # FOREST
            img_name = "tunggul.png"
        
        img_path = os.path.join(base_path, img_name)
        
        try:
            image = pygame.image.load(img_path).convert_alpha()
            # Sesuaikan ukuran gambar menjadi 2x2 (40x40)
            image = pygame.transform.scale(image, (self.image_size, self.image_size))
        except pygame.error:
            print(f"⚠️ Gambar halangan tidak ditemukan di: {img_path}. Menggunakan placeholder 2x2.")
            image = pygame.Surface((self.image_size, self.image_size))
            color = (101, 67, 33) if theme == Theme.DESERT else (60, 60, 60)
            image.fill(color)
        
        return image

    def randomize_position(self, screen_width, screen_height):
        """Menentukan posisi top-left dan menghitung semua 4 posisi grid."""
        forbidden_left_x_end = 220 
        forbidden_top_y_end = 160 
        
        # Batas grid (dikurangi self.size agar tidak keluar layar)
        x_grid_max = (screen_width - self.image_size) // self.block_size
        y_grid_max = (screen_height - self.image_size) // self.block_size
        
        x = random.randint(0, x_grid_max) * self.block_size
        y = random.randint(0, y_grid_max) * self.block_size
        
        while (x < forbidden_left_x_end and y < forbidden_top_y_end):
            x = random.randint(0, x_grid_max) * self.block_size
            y = random.randint(0, y_grid_max) * self.block_size
            
        # Kosongkan posisi lama dan isi dengan 4 posisi baru
        self.positions.clear()
        for i in range(self.size): # 0, 1
            for j in range(self.size): # 0, 1
                pos_x = x + (i * self.block_size)
                pos_y = y + (j * self.block_size)
                self.positions.append((pos_x, pos_y))
    
    def draw(self, surface):
        """Menggambar gambar 2x2 di posisi top-left."""
        if not self.positions:
            return # Jangan gambar jika belum ada posisi
            
        # Ambil posisi top-left (posisi pertama) untuk menggambar
        top_left_pos = self.positions[0]
        surface.blit(self.image, top_left_pos)