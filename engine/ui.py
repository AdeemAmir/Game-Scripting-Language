import pygame

def draw_menu(screen, font):
    screen.fill((20, 20, 20))
    
    # Title
    title = font.render("GSL GAME ENGINE", True, (255, 255, 255))
    screen.blit(title, (330, 150))

    # Controls Box
    pygame.draw.rect(screen, (50, 50, 50), (250, 220, 400, 200))
    pygame.draw.rect(screen, (255, 255, 255), (250, 220, 400, 200), 2)

    small_font = pygame.font.SysFont("consolas", 20)
    
    lines = [
        "CONTROLS:",
        "----------------",
        "WASD  - Move",
        "ARROWS - Aim",
        "SPACE  - Shoot",
        "  A    - Heal",
        "----------------",
        "ENTER to Start"
    ]
    
    y = 240
    for line in lines:
        txt = small_font.render(line, True, (200, 200, 200))
        # Center text in box
        w = txt.get_width()
        screen.blit(txt, (450 - w//2, y))
        y += 22

def draw_game_over(screen, font):
    screen.fill((50, 0, 0))
    text = font.render("GAME OVER", True, (255, 50, 50))
    screen.blit(text, (370, 250))
    hint = font.render("Press R to Quit", True, (200, 200, 200))
    screen.blit(hint, (360, 300))

def draw_win(screen, font):
    screen.fill((0, 50, 0))
    text = font.render("YOU WIN!", True, (255, 255, 255))
    screen.blit(text, (380, 250))
    hint = font.render("Press ESC to Quit", True, (200, 200, 200))
    screen.blit(hint, (340, 300))