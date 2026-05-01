import pygame
import sys
from persistence import load_settings, save_settings, load_leaderboard, save_leaderboard
from ui import draw_text, draw_button, FONT_TITLE, input_name_screen
import racer

pygame.init()
WIDTH, HEIGHT = 400, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("TSIS3 Racer")

settings = load_settings()
leaderboard = load_leaderboard()

def main_menu():
    while True:
        screen.fill((30, 30, 50))
        mouse_pos = pygame.mouse.get_pos()
        clicked = False
        
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit(); sys.exit()
            if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                clicked = True

        draw_text(screen, "RACER", FONT_TITLE, "white", (WIDTH//2, 100))
        
        btn_play = pygame.Rect(100, 200, 200, 50)
        btn_lb = pygame.Rect(100, 280, 200, 50)
        btn_set = pygame.Rect(100, 360, 200, 50)
        btn_quit = pygame.Rect(100, 440, 200, 50)

        if draw_button(screen, "Play", btn_play, mouse_pos, clicked):
            name = input_name_screen(screen)
            if name:
                result = racer.run_game(screen, settings)
                if result:
                    leaderboard.append({"name": name, "score": result['score'], "dist": result['distance']})
                    save_leaderboard(leaderboard)
        
        if draw_button(screen, "Leaderboard", btn_lb, mouse_pos, clicked):
            show_leaderboard()
            
        if draw_button(screen, "Settings", btn_set, mouse_pos, clicked):
            show_settings()
            
        if draw_button(screen, "Quit", btn_quit, mouse_pos, clicked):
            pygame.quit(); sys.exit()

        pygame.display.flip()

def show_leaderboard():
    running = True
    while running:
        screen.fill((30, 30, 50))
        draw_text(screen, "Top 10 Scores", FONT_TITLE, "white", (WIDTH//2, 80))
        
        y = 150
        font = pygame.font.SysFont("Verdana", 20)
        for i, entry in enumerate(sorted(leaderboard, key=lambda x: x['score'], reverse=True)[:10]):
            text = f"{i+1}. {entry['name']} - {entry['score']} pts ({entry['dist']}m)"
            draw_text(screen, text, font, "gold", (WIDTH//2, y))
            y += 30

        mouse_pos = pygame.mouse.get_pos()
        clicked = False
        for event in pygame.event.get():
            if event.type == pygame.QUIT: pygame.quit(); sys.exit()
            if event.type == pygame.MOUSEBUTTONDOWN: clicked = True
            
        btn_back = pygame.Rect(100, 500, 200, 50)
        if draw_button(screen, "Back", btn_back, mouse_pos, clicked):
            running = False
            
        pygame.display.flip()

def show_settings():
    running = True
    global settings
    while running:
        screen.fill((30, 30, 50))
        draw_text(screen, "Settings", FONT_TITLE, "white", (WIDTH//2, 80))
        
        mouse_pos = pygame.mouse.get_pos()
        clicked = False
        for event in pygame.event.get():
            if event.type == pygame.QUIT: pygame.quit(); sys.exit()
            if event.type == pygame.MOUSEBUTTONDOWN: clicked = True

        diff_text = f"Difficulty: {settings['difficulty']}"
        btn_diff = pygame.Rect(50, 200, 300, 50)
        if draw_button(screen, diff_text, btn_diff, mouse_pos, clicked):
            settings['difficulty'] = "Hard" if settings['difficulty'] == "Normal" else "Normal"
            save_settings(settings)

        btn_back = pygame.Rect(100, 500, 200, 50)
        if draw_button(screen, "Back", btn_back, mouse_pos, clicked):
            running = False

        pygame.display.flip()

if __name__ == "__main__":
    main_menu()