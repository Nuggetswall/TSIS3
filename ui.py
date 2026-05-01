import pygame

pygame.font.init()
FONT_TITLE = pygame.font.SysFont("Verdana", 50, bold=True)
FONT_BTN = pygame.font.SysFont("Verdana", 30)
FONT_TEXT = pygame.font.SysFont("Verdana", 20)

def draw_text(surface, text, font, color, center):
    txt_surface = font.render(text, True, color)
    rect = txt_surface.get_rect(center=center)
    surface.blit(txt_surface, rect)

def draw_button(surface, text, rect, mouse_pos, is_clicked):
    color = (100, 200, 100) if rect.collidepoint(mouse_pos) else (50, 150, 50)
    pygame.draw.rect(surface, color, rect, border_radius=10)
    draw_text(surface, text, FONT_BTN, "white", rect.center)
    
    if rect.collidepoint(mouse_pos) and is_clicked:
        return True
    return False

def input_name_screen(screen):
    # Экран ввода имени перед игрой
    name = ""
    clock = pygame.time.Clock()
    while True:
        screen.fill((30, 30, 50))
        draw_text(screen, "Enter Your Name:", FONT_TITLE, "white", (200, 200))
        
        # Поле ввода
        pygame.draw.rect(screen, "white", (50, 280, 300, 50))
        draw_text(screen, name + ("|" if pygame.time.get_ticks() % 1000 < 500 else ""), FONT_BTN, "black", (200, 305))
        
        draw_text(screen, "Press ENTER to start", FONT_TEXT, "gray", (200, 400))
        
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return None
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_RETURN and name.strip():
                    return name.strip()
                elif event.key == pygame.K_BACKSPACE:
                    name = name[:-1]
                else:
                    if len(name) < 10:
                        name += event.unicode
                        
        pygame.display.flip()
        clock.tick(60)