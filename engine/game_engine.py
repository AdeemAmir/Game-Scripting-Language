import pygame
import sys
from engine.entities import Bullet
from engine.game_logic import move_player, get_shoot_direction, enemy_ai
from engine.ui import draw_menu, draw_win, draw_game_over

# Game States
MENU = 0
PLAYING = 1
GAME_OVER = 2
WIN = 3

class GameEngine:
    def __init__(self, state, events, level_loader, compile_logs=None):
        pygame.init()
        self.state = state
        self.events = events
        self.load_next_level_func = level_loader
        self.compile_logs = compile_logs or []

        self.W, self.H = 900, 600
        self.screen = pygame.display.set_mode((self.W, self.H))
        pygame.display.set_caption("GSL Engine")

        self.clock = pygame.time.Clock()
        self.font = pygame.font.SysFont("consolas", 30)
        self.small_font = pygame.font.SysFont("consolas", 14)

        self.bullets = []
        self.shoot_timer = 0
        self.heal_timer = 0
        self.game_status = MENU
        self.show_compile_log = False
        
        self.level_transition_timer = 0
        self.is_transitioning = False

        self.load_background()

    def load_background(self):
        try:
            level_id = self.state.level.get("id", 1)
            path = f"assets/level{level_id}.jpg"
            self.background = pygame.image.load(path)
            self.background = pygame.transform.scale(self.background, (self.W, self.H))
        except:
            self.background = None

    def run(self):
        while True:
            self.clock.tick(60)
            for e in pygame.event.get():
                if e.type == pygame.QUIT:
                    pygame.quit()
                    sys.exit()
                if e.type == pygame.KEYDOWN:
                    self.handle_input(e)

            if self.game_status == PLAYING:
                if not self.is_transitioning:
                    self.update()
                else:
                    self.update_transition()

            self.draw()

    def handle_input(self, e):
        if e.key == pygame.K_F2:
            self.show_compile_log = not self.show_compile_log
        
        if self.game_status == MENU and e.key == pygame.K_RETURN:
            self.game_status = PLAYING
        elif self.game_status == GAME_OVER and e.key == pygame.K_r:
            pygame.quit()
            sys.exit()
        elif self.game_status == WIN and e.key == pygame.K_ESCAPE:
            pygame.quit()
            sys.exit()

    def update(self):
        keys = pygame.key.get_pressed()
        move_player(self.state.player, keys)
        
        dx, dy = get_shoot_direction(keys)
        self.state.player.set_rotation(dx, dy)
        
        if keys[pygame.K_SPACE]:
            self.try_shoot(dx, dy)
        
        # New Healing Mechanic
        if keys[pygame.K_a]:
            self.try_heal()

        # Clamp Player
        self.state.player.x = max(0, min(self.state.player.x, self.W - 40))
        self.state.player.y = max(0, min(self.state.player.y, self.H - 40))

        # Enemies / Bullets / Death Logic (Same as before)
        for enemy in self.state.enemies:
            enemy_ai(enemy, self.state.player, self.state.enemies)
            if enemy.rect().colliderect(self.state.player.rect()):
                self.state.player.health -= 1

        if self.state.player.health <= 0:
            self.game_status = GAME_OVER

        self.update_bullets()
        
        if not self.state.enemies:
            self.start_transition()

    def try_heal(self):
        if self.heal_timer > 0:
            self.heal_timer -= 1
            return

        heal_event = self.events.get("on_heal", {})
        enabled_val = heal_event.get("enabled", 1)
        
        # Check if healing is enabled in script
        if str(enabled_val).lower() in ("false", "0"):
            return

        amount = int(heal_event.get("amount", 0))
        self.state.player.health += amount
        self.heal_timer = 30  # Cooldown

    def try_shoot(self, dx, dy):
        if self.shoot_timer > 0:
            self.shoot_timer -= 1
            return
        if dx == 0 and dy == 0:
            return

        # Check if shooting is enabled
        shoot_event = self.events.get("on_shoot", {})
        enabled_val = shoot_event.get("enabled", 1)
        if str(enabled_val).lower() in ("false", "0"):
            return

        p = self.state.player
        self.bullets.append(Bullet(p.x + 20, p.y + 20, dx, dy))
        self.shoot_timer = 15

    def update_bullets(self):
        dmg = self.events.get("on_hit", {}).get("damage", 10)
        for b in self.bullets[:]:
            b.move()
            if not (0 <= b.x <= self.W and 0 <= b.y <= self.H):
                if b in self.bullets: self.bullets.remove(b)
                continue
            
            hit = False
            for e in self.state.enemies[:]:
                if b.rect().colliderect(e.rect()):
                    e.health -= dmg
                    hit = True
                    if e.health <= 0:
                        self.state.enemies.remove(e)
                    break
            if hit:
                self.bullets.remove(b)

    def start_transition(self):
        self.is_transitioning = True
        self.level_transition_timer = 60

    def update_transition(self):
        self.level_transition_timer -= 1
        if self.level_transition_timer <= 0:
            self.is_transitioning = False
            res = self.load_next_level_func()
            if res is None:
                self.game_status = WIN
            else:
                self.state, self.events, new_logs = res
                self.compile_logs.extend(new_logs)
                self.bullets.clear()
                self.load_background()

    def draw(self):
        if self.background:
            self.screen.blit(self.background, (0, 0))
        else:
            self.screen.fill((30, 30, 30))

        if self.game_status == MENU:
            draw_menu(self.screen, self.font)
        elif self.game_status == GAME_OVER:
            draw_game_over(self.screen, self.font)
        elif self.game_status == WIN:
            draw_win(self.screen, self.font)
        else:
            self.state.player.draw(self.screen)
            for e in self.state.enemies: e.draw(self.screen)
            for b in self.bullets: b.draw(self.screen)
            
            self.draw_text(f"HP: {self.state.player.health}", 10, 10)
            if self.is_transitioning:
                self.draw_text("LEVEL CLEAR", self.W//2-80, self.H//2)

        if self.show_compile_log:
            self.draw_compile_log()
        pygame.display.flip()

    def draw_compile_log(self):
        s = pygame.Surface((500, 400))
        s.set_alpha(220)
        s.fill((0,0,0))
        self.screen.blit(s, (0, 50))
        y = 60
        # Show more logs
        for line in self.compile_logs[-22:]:
            txt = self.small_font.render(line, True, (0, 255, 0))
            self.screen.blit(txt, (10, y))
            y += 16

    def draw_text(self, text, x, y):
        img = self.font.render(text, True, (255, 255, 255))
        self.screen.blit(img, (x, y))