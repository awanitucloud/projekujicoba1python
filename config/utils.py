import pygame
import os

def play_music(file_path):
    """Fungsi untuk memuat dan memutar musik latar belakang secara berulang."""
    if not pygame.mixer.get_init():
        pygame.mixer.init()
    
    try:
        pygame.mixer.music.load(file_path)
        pygame.mixer.music.play(-1)
        print(f"🎵 Memutar musik latar: {file_path}")
    except pygame.error as e:
        print(f"⚠️ Gagal memuat atau memutar musik: {e}. Pastikan file '{file_path}' ada dan formatnya benar (mp3/ogg).")
        pass