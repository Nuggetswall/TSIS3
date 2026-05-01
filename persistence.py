import json
import os

def load_settings():
    if os.path.exists('settings.json'):
        with open('settings.json', 'r') as f:
            return json.load(f)
    # Настройки по умолчанию
    return {"sound": True, "car_color": "Red", "difficulty": "Normal"}

def save_settings(settings):
    with open('settings.json', 'w') as f:
        json.dump(settings, f)

def load_leaderboard():
    if os.path.exists('leaderboard.json'):
        with open('leaderboard.json', 'r') as f:
            return json.load(f)
    return []

def save_leaderboard(board):
    # Сортируем по очкам по убыванию и оставляем только топ-10
    board = sorted(board, key=lambda x: x['score'], reverse=True)[:10]
    with open('leaderboard.json', 'w') as f:
        json.dump(board, f)