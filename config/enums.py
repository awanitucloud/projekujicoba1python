from enum import Enum

class Theme(Enum):
    DESERT = "gurun"
    FOREST = "hutan"

class SnakeType(Enum):
    DESERT = "ular_gurun"
    FOREST = "ular_hutan"

# --- PERUBAHAN SKOR DI SINI ---
class FoodType(Enum):
    FRUIT = 10      # Buah: Diubah menjadi +10 poin
    MEAT = 15       # Daging: Diubah menjadi +15 poin
    POISON = -10    # Racun: Diubah menjadi -10 poin