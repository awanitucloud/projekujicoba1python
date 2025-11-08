import pygame
import time
import os # Import os untuk path gambar

class Credits:
    def __init__(self, screen_width, screen_height):
        self.screen_width = screen_width
        self.screen_height = screen_height
        self.screen = pygame.display.set_mode((self.screen_width, self.screen_height))
        pygame.display.set_caption("Snake Game - Credits")
        self.clock = pygame.time.Clock()
        
        self.title_font = pygame.font.SysFont('arial', 48, bold=True)
        self.header_font = pygame.font.SysFont('arial', 30, bold=True)
        self.text_font = pygame.font.SysFont('arial', 22)
        self.medium_font = pygame.font.SysFont('arial', 22)
        self.small_font = pygame.font.SysFont('arial', 18) 
        
        self.bg_color = (25, 25, 35)
        self.text_color = (240, 240, 240)
        self.highlight_color = (120, 220, 120)
        self.link_color = (100, 149, 237) 

        self.team_members = [
            {"name": "Developer 1 (Ketua)", "role": "Game Logic & Core Design", "img": "member1.png"},
            {"name": "Developer 2", "role": "UI/UX & Graphics", "img": "member2.png"},
            {"name": "Developer 3", "role": "Database & Storage", "img": "member3.png"},
            {"name": "Developer 4", "role": "Sound & Media Integration", "img": "member4.png"},
            {"name": "Developer 5 (Mentor)", "role": "Quality Assurance", "img": "member5.png"},
        ]
        self.photo_size = 80 # Ukuran foto tetap 80px
        self.member_data = self._load_member_data()
        
    def _load_member_data(self):
        """Memuat gambar anggota tim."""
        loaded_data = []
        base_path = "assets"
        
        if not os.path.isdir(base_path):
             os.makedirs(base_path, exist_ok=True)
             print(f"📁 Membuat folder assets: {base_path}")

        for member in self.team_members:
            img_path = os.path.join(base_path, member["img"])
            try:
                img = pygame.image.load(img_path).convert_alpha()
                img = pygame.transform.scale(img, (self.photo_size, self.photo_size))
                member['image'] = img
            except pygame.error:
                print(f"⚠️ Gambar tidak ditemukan di: {img_path}. Menggunakan placeholder.")
                placeholder = pygame.Surface((self.photo_size, self.photo_size))
                placeholder.fill((100, 100, 100))
                member['image'] = placeholder
            
            loaded_data.append(member)
        return loaded_data

    def draw(self):
        self.screen.fill(self.bg_color)
        center_x = self.screen_width // 2
        
        # --- TATA LETAK VERTIKAL (y) DIPADATKAN ---
        
        # 1. Judul dan Overview
        y = 15 # Mulai sedikit lebih tinggi
        title = self.title_font.render("SNAKE GAME", True, self.highlight_color)
        self.screen.blit(title, title.get_rect(center=(center_x, y + 20))) 
        y += 55 # Spasi dikurangi (sebelumnya 60)
        
        desc_header = self.header_font.render("PROJECT OVERVIEW", True, self.text_color)
        self.screen.blit(desc_header, desc_header.get_rect(center=(center_x, y)))
        y += 25 # Spasi dikurangi (sebelumnya 30)
        
        desc_lines = [
            "Game Klasik Snake yang dimodifikasi dengan tema Gurun dan Hutan.",
            "Tantangan: 3 jenis makanan (Buah, Daging, Racun) dan 2 Halangan.",
            "Setiap interaksi (makan/menabrak) akan me-reset posisi semua item secara random."
        ]
        for line in desc_lines:
            text = self.text_font.render(line, True, self.text_color)
            self.screen.blit(text, text.get_rect(center=(center_x, y)))
            y += 24 # Spasi baris dikurangi (sebelumnya 25)
            
        y += 25 # Spasi dikurangi (sebelumnya 30)
        
        # 2. Judul Tim
        member_header = self.header_font.render("DEVELOPER TEAM", True, self.text_color)
        self.screen.blit(member_header, member_header.get_rect(center=(center_x, y)))
        y += 40 # Spasi sebelum foto dikurangi (sebelumnya 50)
        
        # 3. Profil Tim (Grid 3-2)
        profile_spacing_x = 180 
        
        # Perkiraan tinggi konten profil (Foto 80px + 2 baris teks @18px + padding)
        profile_content_height = 125 # (80 + 5 + 18 + 5 + 18)
        profile_row_padding = 15 # Jarak antar baris foto dikurangi (sebelumnya 20)

        # Baris Pertama (3 orang)
        y_pos_row1 = y
        x_pos_row1 = [
            center_x - profile_spacing_x, 
            center_x, 
            center_x + profile_spacing_x
        ]
        
        for i in range(3): 
            if i >= len(self.member_data): break
            member = self.member_data[i]
            x, y_top = (x_pos_row1[i], y_pos_row1)
            
            photo_rect = member['image'].get_rect(midtop=(x, y_top))
            self.screen.blit(member['image'], photo_rect)
            
            name_text = self.small_font.render(member['name'], True, self.highlight_color)
            name_rect = name_text.get_rect(midtop=(x, photo_rect.bottom + 5))
            self.screen.blit(name_text, name_rect)
            
            role_text = self.small_font.render(member['role'], True, self.text_color)
            role_rect = role_text.get_rect(midtop=(x, name_rect.bottom + 5))
            self.screen.blit(role_text, role_rect)

        # Baris Kedua (2 orang)
        y_pos_row2 = y_pos_row1 + profile_content_height + profile_row_padding 
        
        x_pos_row2 = [
            center_x - (profile_spacing_x * 0.7), 
            center_x + (profile_spacing_x * 0.7)
        ]

        for i in range(2): 
            member_index = i + 3
            if member_index >= len(self.member_data): break
            member = self.member_data[member_index]
            x, y_top = (x_pos_row2[i], y_pos_row2)

            photo_rect = member['image'].get_rect(midtop=(x, y_top))
            self.screen.blit(member['image'], photo_rect)
            
            name_text = self.small_font.render(member['name'], True, self.highlight_color)
            name_rect = name_text.get_rect(midtop=(x, photo_rect.bottom + 5))
            self.screen.blit(name_text, name_rect)
            
            role_text = self.small_font.render(member['role'], True, self.text_color)
            role_rect = role_text.get_rect(midtop=(x, name_rect.bottom + 5))
            self.screen.blit(role_text, role_rect)
            
        # 4. Source Code (Mulai SETELAH baris kedua)
        
        # --- PERBAIKAN UTAMA ---
        # Atur 'y' ke posisi SETELAH baris kedua + tinggi konten + spasi minimal
        y = y_pos_row2 + profile_content_height + 20 # Spasi dikurangi (sebelumnya 25)
        
        source_header = self.header_font.render("SOURCE CODE", True, self.text_color)
        self.screen.blit(source_header, source_header.get_rect(center=(center_x, y)))
        y += 25 # Spasi dikurangi (sebelumnya 30)
        
        github_url = "https.github.com/YourUsername/SnakeGameCustom"
        url_text = self.text_font.render(f"GitHub: {github_url}", True, self.link_color)
        self.screen.blit(url_text, url_text.get_rect(center=(center_x, y)))
        
        pygame.display.update()

    def run(self):
        running = True
        while running:
            for event in pygame.event.get():
                if event.type == pygame.QUIT: return "QUIT"
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_ESCAPE or event.key == pygame.K_SPACE or event.key == pygame.K_RETURN:
                        return "MENU"
            self.draw()
            self.clock.tick(60)
        return "MENU"