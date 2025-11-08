import pygame
from database import Database
from config.utils import play_music 
from screens.menu import Menu
from screens.game_screen import GameScreen 
from screens.credits import Credits

# Menggunakan alias 'Game' di file utama agar pemanggilan di logika main loop lebih ringkas
Game = GameScreen 

def main():
    current_screen = "MENU"
    game_settings = {}
    
    # Ganti dengan nama file musik Anda
    play_music('ytmp3free.cc_kahitna-titik-nadir-official-lyric-video-youtubemp3free.org.mp3') 
    
    screen_width = 800
    screen_height = 600

    while True:
        if current_screen == "MENU":
            menu = Menu(screen_width, screen_height)
            result = menu.run()
            
            if result == "START":
                current_screen = "GAME"
                game_settings = {
                    "player_name": menu.player_name,
                    "theme": menu.selected_theme,
                    "snake_type": menu.selected_snake_type
                }
            elif result == "CREDITS":
                current_screen = "CREDITS"
            elif result == "QUIT":
                break
        
        elif current_screen == "GAME":
            game = Game(
                game_settings["player_name"],
                game_settings["theme"],
                game_settings["snake_type"]
            )
            result = game.run()
            
            if result == "RESTART":
                current_screen = "GAME"
            elif result == "MENU":
                current_screen = "MENU"
            elif result == "CREDITS":
                current_screen = "CREDITS"
            elif result == "QUIT":
                break

        elif current_screen == "CREDITS":
            credits_screen = Credits(screen_width, screen_height)
            result = credits_screen.run()
            
            if result == "MENU":
                current_screen = "MENU"
            elif result == "QUIT":
                break

if __name__ == "__main__":
    main()
    pygame.quit()