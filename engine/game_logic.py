import math
import pygame

def move_player(player, keys):
    if keys[pygame.K_w]:
        player.y -= player.speed
    if keys[pygame.K_s]:
        player.y += player.speed
    if keys[pygame.K_a]:
        player.x -= player.speed
    if keys[pygame.K_d]:
        player.x += player.speed

def get_shoot_direction(keys):
    dx = dy = 0
    if keys[pygame.K_UP]:
        dy = -1
    if keys[pygame.K_DOWN]:
        dy = 1
    if keys[pygame.K_LEFT]:
        dx = -1
    if keys[pygame.K_RIGHT]:
        dx = 1
    return dx, dy

def enemy_ai(enemy, player, others):
    # 1. Seek Player
    dx = player.x - enemy.x
    dy = player.y - enemy.y
    dist = max(1, math.hypot(dx, dy))
    
    # Normalize seek vector
    move_x = dx / dist
    move_y = dy / dist

    # 2. Separation (Avoid crowding)
    sep_x, sep_y = 0, 0
    neighbors = 0
    for other in others:
        if other is enemy:
            continue
        ox = enemy.x - other.x
        oy = enemy.y - other.y
        d = math.hypot(ox, oy)
        
        if d < 50: # Detection radius for separation
            # Weight by distance (closer = push away harder)
            force = (50 - d) / 50
            sep_x += (ox / d) * force
            sep_y += (oy / d) * force
            neighbors += 1

    # Combine forces
    # 70% Seek, 30% Separation (if neighbors exist)
    if neighbors > 0:
        final_dx = move_x * 0.7 + (sep_x / neighbors) * 1.5
        final_dy = move_y * 0.7 + (sep_y / neighbors) * 1.5
    else:
        final_dx = move_x
        final_dy = move_y

    # Normalize final movement to maintain constant speed
    final_dist = math.hypot(final_dx, final_dy)
    if final_dist > 0:
        enemy.x += (final_dx / final_dist) * enemy.speed
        enemy.y += (final_dy / final_dist) * enemy.speed