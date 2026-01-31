# ---------------------------
# Constants
# ---------------------------
WIDTH = 800
HEIGHT = 600
CENTRE_X = WIDTH // 2
CENTRE_Y = HEIGHT // 2

ALIEN_ANIMATION_INTERVAL = 30  # change sprite every 0.5s at 60 FPS

LASER_DELAY = 15  # force a shooting delay - approx 0.25 sec at 60 FPS

EXPLOSION_DELAY = 10 # Explosions last for 10 frames lifetime

PLAYER_MARGIN = 20
PLAYER_MOVE = 3

#RGB values of the seven colours used in the game text
COLOUR_WHITE = "#FFFFFF"
COLOUR_BLUE = "#5353F1"
COLOUR_CYAN = "#42E9F4"
COLOUR_GREEN = "#62DE6D"
COLOUR_RED = "#F83B3A"
COLOUR_PINK = "#DB55DD"
COLOUR_YELLOW = "#EBDF64"

# ---------------------------
# Game state variables
# ---------------------------
game_state = "start"  # can be "start", "playing", "gameover"

player_high_score = 0
player_score = 0
player_lives = 3

laser_speed = -5
laser_pause = 0

alien_direction = 1  # 1 = right, -1 = left
alien_drop = 20
alien_speed = 1  # pixels per move
alien_move_timer = 0
alien_animation_timer = 0
alien_laser_speed = 5
alien_fire_chance = 1

player_lasers = []
alien_lasers = []
aliens = []
bases = []
explosions = []
