import pygame
import time
from database import Database
from config.enums import Theme, SnakeType

class Menu:
    def __init__(self, screen_width, screen_height):
        pygame.init()
        self.screen_width = screen_width
        self.screen_height = screen_height
        self.screen = pygame.display.set_mode((self.screen_width, self.screen_height))
        pygame.display.set_caption("Snake Game - Menu")
        
        self.clock = pygame.time.Clock()
        self.font = pygame.font.SysFont('arial', 24)
        self.title_font = pygame.font.SysFont('arial', 48, bold=True)
        self.small_font = pygame.font.SysFont('arial', 18)
        self.medium_font = pygame.font.SysFont('arial', 22)

        self.database = Database()
        
        self.selected_theme = Theme.DESERT
        self.selected_snake_type = SnakeType.DESERT
        self.player_name = ""
        self.active_input = False
        
        self.bg_color = (25, 25, 35)
        self.accent_color = (86, 98, 246)
        self.secondary_color = (56, 56, 79)
        self.text_color = (240, 240, 240)
        self.highlight_color = (120, 220, 120)
        self.warning_color = (255, 105, 97)
        
        self.background = self._create_gradient_background()
        
    def _create_gradient_background(self):
        surface = pygame.Surface((self.screen_width, self.screen_height))
        for y in range(self.screen_height):
            ratio = y / self.screen_height
            r = int(25 + (10 * ratio))
            g = int(25 + (20 * ratio))
            b = int(35 + (25 * ratio))
            pygame.draw.line(surface, (r, g, b), (0, y), (self.screen_width, y))
        return surface

    def draw_rounded_rect(self, surface, color, rect, radius=10):
        x, y, width, height = rect
        try:
            pygame.draw.rect(surface, color, rect, border_radius=radius)
        except:
             points = [(x + radius, y), (x + width - radius, y), (x + width, y + radius), (x + width, y + height - radius), (x + width - radius, y + height), (x + radius, y + height), (x, y + height - radius), (x, y + radius)]
             pygame.draw.polygon(surface, color, points)
             pygame.draw.circle(surface, color, (x + radius, y + radius), radius)
             pygame.draw.circle(surface, color, (x + width - radius, y + radius), radius)
             pygame.draw.circle(surface, color, (x + radius, y + height - radius), radius)
             pygame.draw.circle(surface, color, (x + width - radius, y + height - radius), radius)
        
    def draw_glass_card(self, surface, rect, alpha=180):
        x, y, width, height = rect
        card_surface = pygame.Surface((width, height), pygame.SRCALPHA)
        pygame.draw.rect(card_surface, (*self.secondary_color, alpha), (0, 0, width, height), border_radius=15)
        pygame.draw.rect(card_surface, (*self.accent_color, 100), (0, 0, width, height), 2, border_radius=15)
        surface.blit(card_surface, (x, y))
    
    def draw_button(self, text, x, y, width, height, hover=False, enabled=True):
        color = self.highlight_color if hover and enabled else self.accent_color
        if not enabled: color = (100, 100, 100)
        shadow_rect = (x + 3, y + 3, width, height)
        self.draw_rounded_rect(self.screen, (0, 0, 0, 100), shadow_rect, 12)
        button_rect = (x, y, width, height)
        self.draw_rounded_rect(self.screen, color, button_rect, 12)
        text_surface = self.font.render(text, True, self.text_color)
        text_rect = text_surface.get_rect(center=(x + width/2, y + height/2))
        self.screen.blit(text_surface, text_rect)
        return pygame.Rect(x, y, width, height)
    
    def draw_text_input(self, text, x, y, width, height, active=False):
        input_rect = (x, y, width, height)
        self.draw_rounded_rect(self.screen, self.secondary_color, input_rect, 10)
        border_color = self.highlight_color if active else self.accent_color
        pygame.draw.rect(self.screen, border_color, (x, y, width, height), 2, border_radius=10)
        display_text = text if text else "Enter your name..."
        text_color = self.text_color if text else (150, 150, 150)
        text_surface = self.font.render(display_text, True, text_color)
        self.screen.blit(text_surface, (x + 15, y + 12))
        if active:
            cursor_x = x + 15 + text_surface.get_width() + 2
            pygame.draw.line(self.screen, self.text_color, (cursor_x, y + 10), (cursor_x, y + height - 10), 2)
        return pygame.Rect(x, y, width, height)
    
    def draw_selection_box(self, text, value, x, y, width, height, hover=False):
        box_rect = (x, y, width, height)
        self.draw_rounded_rect(self.screen, self.secondary_color, box_rect, 10)
        border_color = self.highlight_color if hover else self.accent_color
        pygame.draw.rect(self.screen, border_color, (x, y, width, height), 2, border_radius=10)
        text_surface = self.font.render(text, True, self.text_color)
        value_surface = self.small_font.render(value, True, self.highlight_color)
        text_rect = text_surface.get_rect(center=(x + width//2, y + height//3))
        value_rect = value_surface.get_rect(center=(x + width//2, y + 2*height//3))
        self.screen.blit(text_surface, text_rect)
        self.screen.blit(value_surface, value_rect)
        return pygame.Rect(x, y, width, height)
    
    def draw_highscores(self, x, y):
        highscores = self.database.get_top_scores(5)
        title_text = self.font.render("HIGH SCORES", True, self.highlight_color)
        self.screen.blit(title_text, (x + 20, y + 20))
        if highscores:
            for i, score in enumerate(highscores):
                if i == 0: rank_color = (255, 215, 0)
                elif i == 1: rank_color = (192, 192, 192)
                elif i == 2: rank_color = (205, 127, 50)
                else: rank_color = (200, 200, 200)
                score_text = self.small_font.render(f"{i+1}. {score['name']} - {score['score']}", True, rank_color)
                self.screen.blit(score_text, (x + 30, y + 60 + i * 25))
        else:
            no_scores = self.small_font.render("No scores yet!", True, self.text_color)
            self.screen.blit(no_scores, (x + 30, y + 80))
    
    def draw_title(self):
        title_text = self.title_font.render("SNAKE GAME", True, self.highlight_color)
        subtitle_text = self.small_font.render("Classic Arcade Experience", True, self.text_color)
        title_rect = title_text.get_rect(center=(self.screen_width//2, 80))
        subtitle_rect = subtitle_text.get_rect(center=(self.screen_width//2, 130))
        self.screen.blit(title_text, title_rect)
        self.screen.blit(subtitle_text, subtitle_rect)
    
    def draw_decorative_elements(self):
        for i in range(3):
            x = (pygame.time.get_ticks() // 50 + i * 150) % (self.screen_width + 300) - 150
            y = 200 + i * 100
            size = 30 + i * 10
            color = (self.accent_color[0]//2, self.accent_color[1]//2, self.accent_color[2]//2, 30)
            pygame.draw.circle(self.screen, color, (x, y), size, 1)

    def run(self):
        running = True
        start_button_rect = None
        theme_button_rect = None
        snake_button_rect = None
        name_input_rect = None
        
        while running:
            mouse_pos = pygame.mouse.get_pos()
            
            for event in pygame.event.get():
                if event.type == pygame.QUIT: return "QUIT"
                
                if event.type == pygame.MOUSEBUTTONDOWN:
                    if start_button_rect and start_button_rect.collidepoint(mouse_pos):
                        if self.player_name.strip(): return "START"
                    if theme_button_rect and theme_button_rect.collidepoint(mouse_pos):
                        self.selected_theme = Theme.FOREST if self.selected_theme == Theme.DESERT else Theme.DESERT
                    if snake_button_rect and snake_button_rect.collidepoint(mouse_pos):
                        self.selected_snake_type = SnakeType.FOREST if self.selected_snake_type == SnakeType.DESERT else SnakeType.DESERT
                    if name_input_rect and name_input_rect.collidepoint(mouse_pos):
                        self.active_input = True
                    else:
                        self.active_input = False
                
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_c: return "CREDITS"
                        
                    if self.active_input:
                        if event.key == pygame.K_RETURN: self.active_input = False
                        elif event.key == pygame.K_BACKSPACE: self.player_name = self.player_name[:-1]
                        else:
                            if len(self.player_name) < 15: self.player_name += event.unicode
                
            self.screen.blit(self.background, (0, 0))
            self.draw_decorative_elements()
            self.draw_title()
            
            left_x = 150; left_y = 210
            
            name_label = self.font.render("PLAYER NAME", True, self.text_color)
            self.screen.blit(name_label, (left_x, left_y))
            name_input_rect = self.draw_text_input(self.player_name, left_x, left_y + 35, 250, 45, self.active_input)
            
            theme_label = self.font.render("THEME", True, self.text_color)
            self.screen.blit(theme_label, (left_x, left_y + 100))
            theme_button_rect = self.draw_selection_box("Select Theme", self.selected_theme.value, left_x, left_y + 135, 250, 60, theme_button_rect and theme_button_rect.collidepoint(mouse_pos) if theme_button_rect else False)
            
            snake_label = self.font.render("SNAKE TYPE", True, self.text_color)
            self.screen.blit(snake_label, (left_x, left_y + 215))
            snake_button_rect = self.draw_selection_box("Select Snake", self.selected_snake_type.value, left_x, left_y + 250, 250, 60, snake_button_rect and snake_button_rect.collidepoint(mouse_pos) if snake_button_rect else False)
            
            start_enabled = bool(self.player_name.strip())
            start_button_rect = self.draw_button("START GAME", left_x, left_y + 330, 250, 50, start_button_rect and start_button_rect.collidepoint(mouse_pos) if start_button_rect else False, start_enabled)
            
            right_x = 480; right_y = 210
            highscores_card = pygame.Rect(right_x, right_y, 220, 200)
            self.draw_glass_card(self.screen, highscores_card, 180)
            self.draw_highscores(right_x, right_y)
            
            credits_info = self.small_font.render("Press C for Credits", True, self.text_color)
            self.screen.blit(credits_info, (self.screen_width - 150, self.screen_height - 30))

            if not self.player_name.strip() and start_button_rect and start_button_rect.collidepoint(mouse_pos):
                warning_text = self.small_font.render("Please enter your name first!", True, self.warning_color)
                self.screen.blit(warning_text, (left_x, left_y + 385))
            
            pygame.display.update()
            self.clock.tick(60)
        return "QUIT"