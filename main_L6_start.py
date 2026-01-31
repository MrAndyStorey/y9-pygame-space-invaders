import os
os.environ['SDL_VIDEO_CENTERED'] = '1'  # Keep the game window in the middle

import random
import pgzrun
from config import *

player = Actor("player_ship_trad_green")
player.bottom = HEIGHT - 10
player.x = CENTRE_X

# ------------------------------------------------------
# CUSTOM FUNCTIONS
# ------------------------------------------------------

def alien_movement():
    global alien_direction
    move_sideways = True
    
    for alien in aliens:
        if (alien.right + alien_speed * alien_direction > WIDTH) or \
           (alien.left + alien_speed * alien_direction < 0):
            move_sideways = False

    if move_sideways:
        for alien in aliens:
            alien.x += alien_speed * alien_direction
    else:
        for alien in aliens:
            alien.y += alien_drop
        alien_direction *= -1





def alien_creation():
    alien_colours = ["alien_10_red", "alien_20_cyan", "alien_30_pink"]
    for row in range(3):
        for col in range(8):
            x = 80 + col * 80
            y = 60 + row * 60
            alien = Actor(alien_colours[row] + "_1", (x, y))
            alien.base_name = alien_colours[row]
            alien.frame = 1
            aliens.append(alien)

def alien_animation():
    global alien_animation_timer
    alien_animation_timer += 1
    if alien_animation_timer >= ALIEN_ANIMATION_INTERVAL:
        alien_animation_timer = 0
        for alien in aliens:
            if alien.frame == 1:
                alien.frame = 2
            else:
                alien.frame = 1
            alien.image = f"{alien.base_name}_{alien.frame}"

def alien_score(hit_alien):
    return int(hit_alien.image.split("_")[1])

def reset_game(reset_score=True, reset_lives=True):
    global player, player_high_score, player_score, player_lives, lasers, enemy_lasers, enemies, game_state
    if reset_score:
        player_score = 0
    if reset_lives:
        player_lives = 3

    player.x = CENTRE_X

    player_lasers.clear()
    alien_lasers.clear()
    aliens.clear()
    bases.clear()
    
    alien_creation()
    
    game_state = "playing"



# ------------------------------------------------------
# DRAW THE GAME
# ------------------------------------------------------
def draw():
    screen.clear()
    screen.blit("background_1", (0, 0))

    screen.draw.text(
        "SCORE: " + str(player_score),
        topleft=(20, 10),
        fontsize=18,
        fontname="pressstart2p-regular.ttf"
    )

    screen.draw.text(
        "HI-SCORE: " + str(player_high_score),
        topleft=(300, 10),
        fontsize=18,
        fontname="pressstart2p-regular.ttf"
    )

    screen.draw.text(
        "LIVES: " + str(player_lives),
        topleft=(WIDTH - 160, 10),
        fontsize=18,
        fontname="pressstart2p-regular.ttf"
    )

    for laser in player_lasers:
        laser.draw()

    for alien in aliens:
        alien.draw()

    for explosion in explosions:
        explosion[0].draw()
    

    player.draw()
    

# ------------------------------------------------------
# UPDATE THE GAME
# ------------------------------------------------------
def update():
    global player_score, player_lives
    global laser_pause, game_state
    global alien_animation_timer, alien_speed, alien_laser_speed, alien_fire_chance
    
    if keyboard.left and player.x > PLAYER_MARGIN:
        player.x -= PLAYER_MOVE

    if keyboard.right and player.x < WIDTH - PLAYER_MARGIN:
        player.x += PLAYER_MOVE

    if laser_pause > 0:
        laser_pause -= 1

    if keyboard.space and laser_pause == 0:
        laser_pause = LASER_DELAY
        laser = Actor("laser_white")
        laser.pos = player.pos
        player_lasers.append(laser)

    for laser in player_lasers:
        laser.y += laser_speed
        if laser.y < 0:
            player_lasers.remove(laser)
        else:
            for alien in aliens:
                if laser.colliderect(alien):
                    aliens.remove(alien)
                    player_lasers.remove(laser)
                    player_score += alien_score(alien)
                    
                    explosions.append([Actor("explosion_yellow", center=alien.center), EXPLOSION_DELAY])

    for explosion in explosions:
        explosion[1] -= 1
        if explosion[1] < 0:
            explosions.remove(explosion)

    alien_movement()

    alien_animation()
    
# ------------------------------------------------------
# START THE GAME
# ------------------------------------------------------
reset_game()
