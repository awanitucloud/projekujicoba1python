import pygame
import random
import time
from database import Database
from models.snake import Snake
from models.food import Food
from models.obstacle import Obstacle
from config.enums import Theme, FoodType, SnakeType 

class GameScreen:
    def __init__(self, player_name, theme, snake_type):
        pygame.init()
        self.screen_width = 800
        self.screen_height = 600
        self.screen = pygame.display.set_mode((self.screen_width, self.screen_height))
        pygame.display.set_caption("Snake Game")
        
        self.block_size = 20 # Ukuran block tetap 20

        self.clock = pygame.time.Clock()
        self.font = pygame.font.SysFont('arial', 18)
        self.medium_font = pygame.font.SysFont('arial', 22)
        self.big_font = pygame.font.SysFont('arial', 50)
        self.menu_font = pygame.font.SysFont('arial', 30)
        
        self.player_name = player_name
        self.theme = theme
        self.snake_type = snake_type
        # Ular tetap 1x1 (20x20)
        self.snake = Snake(snake_type, block_size=self.block_size) 
        
        self.foods = [] 
        self.obstacles = []
        self._full_random_reset(theme)
        
        self.database = Database()
        
        self.score = 0
        self.level = 1
        self.speed = 8
        self.max_speed = 15
        self.paused = False
        self.game_over = False
        self.new_highscore = False  
        self.score_saved = False
        
        if theme == Theme.DESERT:
            self.bg_color = (245, 222, 179)
            self.grid_color = (210, 180, 140)
        else:
            self.bg_color = (34, 139, 34)
            self.grid_color = (0, 100, 0)
        
        self.pause_buttons = []
        self.selected_pause_button = 0

    def _reposition_items(self, theme):
        """Memastikan semua makanan dan rintangan tidak tumpang tindih."""
        
        forbidden_positions = list(self.snake.positions)
        
        # Reposisi Rintangan (2x2)
        for obstacle in self.obstacles:
            obstacle.randomize_position(self.screen_width, self.screen_height) 
            is_overlapping = any(pos in forbidden_positions for pos in obstacle.positions)
            while is_overlapping:
                obstacle.randomize_position(self.screen_width, self.screen_height)
                is_overlapping = any(pos in forbidden_positions for pos in obstacle.positions)
            forbidden_positions.extend(obstacle.positions)

        # Reposisi Makanan (2x2)
        for food_item in self.foods:
            food_item.randomize_position_safe(self.screen_width, self.screen_height) 
            is_overlapping = any(pos in forbidden_positions for pos in food_item.positions)
            while is_overlapping:
                food_item.randomize_position_safe(self.screen_width, self.screen_height) 
                is_overlapping = any(pos in forbidden_positions for pos in food_item.positions)
            forbidden_positions.extend(food_item.positions)

    def _full_random_reset(self, theme):
        # Fungsi yang hanya fokus pada inisialisasi ulang Food dan Obstacle
        self.foods.clear()
        num_foods = 3 
        for _ in range(num_foods):
            # Makanan menggunakan block_size 20 (untuk 2x2 = 40px)
            new_food = Food(theme, block_size=self.block_size)
            self.foods.append(new_food)

        self.obstacles.clear()
        num_obstacles = 2
        for _ in range(num_obstacles):
            # Rintangan menggunakan block_size 20 (untuk 2x2 = 40px)
            new_obstacle = Obstacle(theme, block_size=self.block_size)
            self.obstacles.append(new_obstacle)

        self._reposition_items(theme)

    def _handle_food_and_score(self, new_head_pos):
        """Fungsi khusus untuk logika makan, skor, dan level up."""
        food_eaten = False
        eaten_food_index = -1
        
        # Cek tabrakan dengan 4 posisi makanan
        for i, food_item in enumerate(self.foods):
            if new_head_pos in food_item.positions:
                food_eaten = True; eaten_food_index = i; break

        if food_eaten:
            score_change = self.foods[eaten_food_index].type.value
            if score_change > 0: self.score += score_change
            else:
                self.score = max(0, self.score + score_change)
                if len(self.snake.positions) > 3: self.snake.positions.pop() 

            self.level = self.score // 50 + 1
            self.speed = min(8 + self.level, self.max_speed)
            self._full_random_reset(self.theme)
            return True
        return False
        
    def draw_grid(self):
        # Menggambar grid 20x20
        for x in range(0, self.screen_width, self.block_size):
            pygame.draw.line(self.screen, self.grid_color, (x, 0), (x, self.screen_height), 1)
        for y in range(0, self.screen_height, self.block_size):
            pygame.draw.line(self.screen, self.grid_color, (0, y), (self.screen_width, y), 1)
    
    def draw_game_stats(self):
        # --- PERUBAHAN DI SINI ---
        TEXT_COLOR = (0, 0, 0) # Teks default selalu hitam
        
        # Teks skor sekarang juga selalu hitam
        score_color = TEXT_COLOR 
        # -------------------------

        is_current_highscore = self.database.is_new_highscore(self.score)
        
        y_pos = 20
        name_text = self.medium_font.render(f"Player: {self.player_name}", True, TEXT_COLOR)
        self.screen.blit(name_text, (20, y_pos)); y_pos += 30
        
        score_text = self.medium_font.render(f"Score: {self.score}", True, score_color) # <-- Menggunakan score_color (hitam)
        self.screen.blit(score_text, (20, y_pos)); y_pos += 30
        
        level_text = self.medium_font.render(f"Level: {self.level}", True, TEXT_COLOR)
        self.screen.blit(level_text, (20, y_pos)); y_pos += 30
        speed_text = self.medium_font.render(f"Speed: {self.speed} FPS", True, TEXT_COLOR)
        self.screen.blit(speed_text, (20, y_pos)); y_pos += 30
        
        if is_current_highscore:
            # --- PERUBAHAN DI SINI ---
            # Teks "POTENTIAL HIGHSCORE!" sekarang juga hitam
            highscore_text = self.font.render("POTENTIAL HIGHSCORE!", True, TEXT_COLOR) # <-- Diubah ke TEXT_COLOR
            # -------------------------
            self.screen.blit(highscore_text, (20, y_pos))
    
    def draw_highscores_sidebar(self):
        """Draw high scores di kanan atas dengan ranking 1-5 (Real-time update dengan nama pemain)"""
        
        # Tentukan warna teks default: HITAM
        TEXT_COLOR = (0, 0, 0) # Teks default selalu hitam
        
        highscores = self.database.get_top_scores(5)
        
        # Judul (Gunakan TEXT_COLOR = Hitam)
        title_text = self.medium_font.render("HIGH SCORES", True, TEXT_COLOR)
        self.screen.blit(title_text, (self.screen_width - 180, 20))
        
        temp_scores = list(highscores)
        
        if self.database.is_new_highscore(self.score) and self.score > 0:
            current_score_entry = {"name": self.player_name + " (YOU)", "score": self.score, "level": self.level, "theme": self.theme.value, "snake_type": self.snake_type.value, "timestamp": time.time()}
            temp_scores = [s for s in temp_scores if not (s.get('name') == self.player_name and s.get('score') <= self.score)]
            temp_scores.append(current_score_entry)
            temp_scores.sort(key=lambda x: x["score"], reverse=True)
            temp_scores = temp_scores[:5]

        if temp_scores:
            for i, score_entry in enumerate(temp_scores):
                
                # --- PERUBAHAN DI SINI ---
                # Warna ranking (nomor 1., 2., dst.) selalu hitam
                rank_color = TEXT_COLOR 
                
                # Warna teks skor (Nama - Skor) selalu hitam
                score_color = TEXT_COLOR
                # -------------------------
                
                rank_text = self.font.render(f"{i+1}.", True, rank_color) # <-- Menggunakan rank_color (hitam)
                self.screen.blit(rank_text, (self.screen_width - 180, 60 + i * 25))
                
                display_name = score_entry['name']
                name_score_text = self.font.render(f"{display_name} - {score_entry['score']}", True, score_color) # <-- Menggunakan score_color (hitam)
                self.screen.blit(name_score_text, (self.screen_width - 150, 60 + i * 25))
        else:
            # "No scores yet!" (Gunakan TEXT_COLOR = Hitam)
            no_scores = self.font.render("No scores yet!", True, TEXT_COLOR)
            self.screen.blit(no_scores, (self.screen_width - 180, 60))
    
    def draw_pause_menu(self):
        # Teks di sini tetap PUTIH karena ada overlay gelap
        overlay = pygame.Surface((self.screen_width, self.screen_height), pygame.SRCALPHA)
        overlay.fill((0, 0, 0, 180))
        self.screen.blit(overlay, (0, 0))
        pause_text = self.big_font.render('GAME PAUSED', True, (255, 255, 255))
        self.screen.blit(pause_text, (self.screen_width//2 - 130, self.screen_height//2 - 100))
        
        self.pause_buttons = [
            {"text": "▶ CONTINUE", "action": "CONTINUE", "rect": pygame.Rect(self.screen_width//2 - 100, self.screen_height//2 - 40, 200, 45)},
            {"text": "🏠 BACK TO MENU", "action": "MENU", "rect": pygame.Rect(self.screen_width//2 - 100, self.screen_height//2 + 15, 200, 45)},
            {"text": "📜 CREDITS", "action": "CREDITS", "rect": pygame.Rect(self.screen_width//2 - 100, self.screen_height//2 + 70, 200, 45)},
            {"text": "🔄 RESTART GAME", "action": "RESTART", "rect": pygame.Rect(self.screen_width//2 - 100, self.screen_height//2 + 125, 200, 45)}
        ]
        
        for i, button in enumerate(self.pause_buttons):
            text_color = (120, 255, 120) if i == self.selected_pause_button else (255, 255, 255)
            button_text = self.menu_font.render(button["text"], True, text_color)
            text_rect = button_text.get_rect(center=button["rect"].center)
            self.screen.blit(button_text, text_rect)
    
    def handle_pause_events(self, event):
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_UP: self.selected_pause_button = (self.selected_pause_button - 1) % len(self.pause_buttons)
            elif event.key == pygame.K_DOWN: self.selected_pause_button = (self.selected_pause_button + 1) % len(self.pause_buttons)
            elif event.key == pygame.K_RETURN: return self.pause_buttons[self.selected_pause_button]["action"]
            elif event.key == pygame.K_SPACE: return "CONTINUE"
            elif event.key == pygame.K_ESCAPE: return "CONTINUE"
        elif event.type == pygame.MOUSEBUTTONDOWN:
            mouse_pos = pygame.mouse.get_pos()
            for i, button in enumerate(self.pause_buttons):
                if button["rect"].collidepoint(mouse_pos):
                    self.selected_pause_button = i
                    return button["action"]
        return None
    
    def handle_events(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit() 
                quit()          
            
            if event.type == pygame.KEYDOWN:
                if not self.game_over:
                    if event.key == pygame.K_SPACE:
                        self.paused = not self.paused
                        if self.paused: self.selected_pause_button = 0
                        return True
                    
                    if self.paused:
                        result = self.handle_pause_events(event)
                        if result == "CONTINUE": self.paused = False
                        elif result: return result
                    
                    if not self.paused and not self.game_over:
                        if event.key == pygame.K_RIGHT: self.snake.change_to = "RIGHT"
                        if event.key == pygame.K_LEFT: self.snake.change_to = "LEFT"
                        if event.key == pygame.K_UP: self.snake.change_to = "UP"
                        if event.key == pygame.K_DOWN: self.snake.change_to = "DOWN"
                
                if self.game_over:
                    if event.key == pygame.K_r: return "RESTART"
                    if event.key == pygame.K_m: return "MENU"
                    if event.key == pygame.K_c: return "CREDITS"
        
        if self.paused:
            mouse_pos = pygame.mouse.get_pos()
            for i, button in enumerate(self.pause_buttons):
                if button["rect"].collidepoint(mouse_pos):
                    self.selected_pause_button = i

        return True
    
    def update(self):
        if self.paused or self.game_over: return
        new_head_pos = self.snake.move(self.screen_width, self.screen_height, self.snake.block_size)
        
        # Cek tabrakan dengan Rintangan (2x2)
        all_obstacle_positions = [pos for obs in self.obstacles for pos in obs.positions]
        
        if new_head_pos in all_obstacle_positions:
            print("💥 GAME OVER: Menabrak Halangan!")
            self.game_over = True
            if not self.score_saved:
                self.database.add_score(self.player_name, self.score, self.level, self.theme.value, self.snake_type.value)
                self.score_saved = True
            return

        # Cek tabrakan dengan Makanan (2x2)
        if not self._handle_food_and_score(new_head_pos):
            self.snake.trim_tail()
        
        # Cek tabrakan dengan Diri Sendiri
        if self.snake.check_collision():
            self.game_over = True
            if not self.score_saved:
                self.database.add_score(self.player_name, self.score, self.level, self.theme.value, self.snake_type.value)
                self.score_saved = True

    def draw(self):
        self.screen.fill(self.bg_color)
        self.draw_grid()
        
        if not self.game_over:
            self.snake.draw(self.screen)
            for obstacle_item in self.obstacles: obstacle_item.draw(self.screen)
            for food_item in self.foods: food_item.draw(self.screen)
            self.draw_game_stats()
            self.draw_highscores_sidebar()
            if self.paused: self.draw_pause_menu()
        else:
            # Teks di sini tetap PUTIH/TERANG karena ada overlay gelap
            overlay = pygame.Surface((self.screen_width, self.screen_height), pygame.SRCALPHA)
            overlay.fill((0, 0, 0, 180))
            self.screen.blit(overlay, (0, 0))
            
            game_over_text = self.big_font.render('GAME OVER', True, (255, 100, 100))
            self.screen.blit(game_over_text, (self.screen_width//2 - 140, self.screen_height//2 - 80))
            
            score_text = self.medium_font.render(f'Final Score: {self.score}', True, (255, 255, 255))
            level_text = self.medium_font.render(f'Final Level: {self.level}', True, (255, 255, 255))
            self.screen.blit(score_text, (self.screen_width//2 - 80, self.screen_height//2 - 20))
            self.screen.blit(level_text, (self.screen_width//2 - 80, self.screen_height//2 + 10))
            
            is_new_highscore_final = self.database.is_new_highscore(self.score) and self.score > 0
            if is_new_highscore_final:
                highscore_msg = self.medium_font.render('NEW HIGHSCORE!', True, (255, 215, 0))
                self.screen.blit(highscore_msg, (self.screen_width//2 - 90, self.screen_height//2 + 40))
            else:
                regular_msg = self.medium_font.render('Score saved to database', True, (200, 200, 255))
                self.screen.blit(regular_msg, (self.screen_width//2 - 110, self.screen_height//2 + 40))
            
            restart_text = self.medium_font.render('Press R to Restart', True, (200, 230, 255))
            menu_text = self.medium_font.render('Press M for Menu (C for Credits)', True, (200, 230, 255))
            self.screen.blit(restart_text, (self.screen_width//2 - 100, self.screen_height//2 + 70))
            self.screen.blit(menu_text, (self.screen_width//2 - 150, self.screen_height//2 + 100))
        
        pygame.display.update()
    
    def run(self):
        running = True
        while running:
            result = self.handle_events()
            if result == "RESTART" or result == "MENU" or result == "CREDITS" or not result: return result
            self.update()
            self.draw()
            self.clock.tick(self.speed)
        return "QUIT"