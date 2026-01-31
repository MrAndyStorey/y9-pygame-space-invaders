import os
os.environ['SDL_VIDEO_CENTERED'] = '1'  # Keep the game window in the middle

import random
import pgzrun
from config import *

player = Actor("player_ship_trad_blue")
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

    x = CENTRE_X - (WIDTH // 3)
    for col in range(3):
        base = Actor("base_green_1", (x, HEIGHT - 100))
        base.base_name = "base_green"
        base.frame = 1
        bases.append(base)
        x = x + (WIDTH // 3)
            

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
    screen.blit("background_3", (0, 0))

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

    for base in bases:
        base.draw()

    for laser in player_lasers:
        laser.draw()

    for laser in alien_lasers:
        laser.draw()
    
    for alien in aliens:
        alien.draw()

    for explosion in explosions:
        explosion[0].draw()
    

    player.draw()
    if game_state == "start":
        screen.draw.text(
            "PRESS ENTER TO START",
            center=(CENTRE_X, CENTRE_Y),
            fontsize=32,
            fontname="pressstart2p-regular.ttf",
            color=COLOUR_YELLOW)
    elif game_state == "gameover":
        screen.draw.text(
            "GAME OVER",
            center=(CENTRE_X, CENTRE_Y - 40),
            fontsize=72,
            fontname="pressstart2p-regular.ttf",
            color=COLOUR_RED
        )
        screen.draw.text(
            "PRESS ENTER TO RESTART",
            center=(CENTRE_X, CENTRE_Y + 40),
            fontsize=32,
            fontname="pressstart2p-regular.ttf",
            color=COLOUR_YELLOW
        )


# ------------------------------------------------------
# UPDATE THE GAME
# ------------------------------------------------------
def update():
    global player_score, player_lives, player_high_score
    global laser_pause, game_state
    global alien_animation_timer, alien_speed, alien_laser_speed, alien_fire_chance

    if game_state != "gameover":
        if player_score > player_high_score:
            player_high_score = player_score
    
    if keyboard.RETURN:
        if game_state != "playing":
            reset_game()

    if game_state != "playing":
        return

            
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
        sounds.laser_1.play(1)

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
                    sounds.explosion_1.play(1)

    for explosion in explosions:
        explosion[1] -= 1
        if explosion[1] < 0:
            explosions.remove(explosion)
            
    for alien in aliens:
        if random.randrange(0,1000) < alien_fire_chance:
            laser = Actor("laser_red", pos=alien.pos)
            alien_lasers.append(laser)
            sounds.laser_5.play(1)

    for laser in alien_lasers:
        laser.y += alien_laser_speed
        if laser.top > HEIGHT:
            alien_lasers.remove(laser)
        elif laser.colliderect(player):
            alien_lasers.remove(laser)
            player_lives -= 1
            sounds.player_hit_1.play(1)
            if player_lives <= 0:
                game_state = "gameover"
        else:
            for base in bases:
                if laser.colliderect(base):
                    bases.remove(base)
                    alien_lasers.remove(laser)
                    explosions.append([Actor("explosion_yellow", center=base.center), EXPLOSION_DELAY])
                    sounds.explosion_1.play(1)

    alien_movement()

    alien_animation()
    
    for alien in aliens:
        if alien.bottom >= HEIGHT:
            game_state = "gameover"


    if len(aliens) == 0:
        alien_speed += 0.2
        sounds.more_aliens_1.play(1)
        reset_game(reset_score=False, reset_lives=False)
        
# ------------------------------------------------------
# START THE GAME
# ------------------------------------------------------
reset_game()
game_state = "start"
sounds.soundtrack_1.play(-1)
