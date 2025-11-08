import json
import os
import time

class Database:
    def __init__(self):
        self.filename = "highscores.json"
        self.highscores = self.load_highscores()
    
    def load_highscores(self):
        if os.path.exists(self.filename):
            with open(self.filename, 'r') as f:
                return json.load(f)
        return []
    
    def save_highscores(self):
        with open(self.filename, 'w') as f:
            json.dump(self.highscores, f, indent=4)
    
    def add_score(self, name, score, level, theme, snake_type):
        new_score = {
            "name": name,
            "score": score,
            "level": level,
            "theme": theme,
            "snake_type": snake_type,
            "timestamp": time.time()
        }
        
        print(f"🔄 Menambahkan score baru: {name} - {score}")
        
        self.highscores.append(new_score)
        self.highscores.sort(key=lambda x: x["score"], reverse=True)
        self.save_highscores()
        
        displayed_scores = [f'{s["name"]}:{s["score"]}' for s in self.highscores[:5]]
        print(f"✅ Highscores terupdate: {displayed_scores}")
    
    def get_top_scores(self, count=5):
        return self.highscores[:count]
    
    def is_new_highscore(self, score):
        if len(self.highscores) < 5:
            return score > 0
        return score >= self.highscores[4]["score"]