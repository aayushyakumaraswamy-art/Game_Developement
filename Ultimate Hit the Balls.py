import pygame
import random
import sys

# Initialize
pygame.init()

# Screen setup
WIDTH, HEIGHT = 600, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Catch the Falling Stars")

# Colors
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
BLUE = (100, 149, 237)
YELLOW = (255, 215, 0)
RED = (220, 20, 60)
GREEN = (0,255,0)
PINK = (255,0,255)
ORANGE = (255,156,0)


# Clock & font
clock = pygame.time.Clock()
font = pygame.font.SysFont("Arial", 28)
title_font = pygame.font.SysFont("Tahoma", 35)

# ------------------ PLAYER CLASS ------------------
class Player(pygame.sprite.Sprite):
    def __init__(self):
        super().__init__()
        self.image = pygame.Surface((60, 20))
        self.image.fill(BLUE)
        self.rect = self.image.get_rect(midbottom=(WIDTH//2, HEIGHT-10))
        self.speed = 6

    def update(self):
        keys = pygame.key.get_pressed()
        if keys[pygame.K_LEFT] and self.rect.left > 0:
            self.rect.x -= self.speed
        if keys[pygame.K_RIGHT] and self.rect.right < WIDTH:
            self.rect.x += self.speed

# ------------------ STAR CLASS ------------------
class Star(pygame.sprite.Sprite):
    def __init__(self, speed, color):
        super().__init__()
        self.image = pygame.Surface((20, 20), pygame.SRCALPHA)
        pygame.draw.circle(self.image, color, (10, 10), 10)
        self.rect = self.image.get_rect(center=(random.randint(20, WIDTH-20), 0))
        self.speed = speed

    def update(self):
        self.rect.y += self.speed
        if self.rect.top > HEIGHT:
            global missed
            missed += 1
            self.kill()

# ------------------ BUTTON HELPER ------------------
def draw_button(rect, text_str):
    pygame.draw.rect(screen, BLACK, rect)
    pygame.draw.rect(screen, WHITE, rect, 3)
    text = font.render(text_str, True, WHITE)
    screen.blit(text, text.get_rect(center=rect.center))

# ------------------ HOME MENU ------------------
start_rect = pygame.Rect(WIDTH // 2 - 100, HEIGHT // 2 - 120, 200, 50)
exit_rect = pygame.Rect(WIDTH // 2 - 100, HEIGHT // 2 - 40, 200, 50)
settings_rect = pygame.Rect(WIDTH // 2 - 100, HEIGHT // 2 + 40, 200, 50)
help_rect = pygame.Rect(WIDTH // 2 - 100, HEIGHT // 2 + 120, 200, 50)

def draw_home():
    screen.fill(BLUE)
    title_text = title_font.render("WELCOME TO THE HOME SCREEN", True, WHITE)
    screen.blit(title_text, title_text.get_rect(center=(WIDTH // 2 , HEIGHT // 4 - 50)))
    draw_button(start_rect, "START")
    draw_button(exit_rect, "EXIT")
    draw_button(settings_rect, "SETTINGS")
    draw_button(help_rect, "HELP")

# ------------------ SETTINGS MENU ------------------
Sound_rect = pygame.Rect(WIDTH // 2 - 100, HEIGHT // 2 - 120, 200, 50)
Level_rect = pygame.Rect(WIDTH // 2 - 100, HEIGHT // 2 - 40, 200, 50)
Back_rect = pygame.Rect(WIDTH // 2 - 100, HEIGHT // 2 + 40, 200, 50)


def draw_settings():
    screen.fill(RED)
    title_text = title_font.render("SETTINGS", True, WHITE)
    screen.blit(title_text, title_text.get_rect(center=(WIDTH // 2 , HEIGHT // 4 - 50)))
    draw_button(Sound_rect, "SOUND")
    draw_button(Level_rect, "LEVEL")
    draw_button(Back_rect, "BACK")

Back3_rect = pygame.Rect(WIDTH // 2 - 100, HEIGHT // 2 + 120, 200, 50)

def draw_help():
    screen.fill(GREEN)
    draw_button(Back3_rect,"BACK")


# ------------------ LEVEL MENU ------------------
Level1_rect = pygame.Rect(WIDTH // 2 - 100, HEIGHT // 2 - 120, 200, 50)
Level2_rect = pygame.Rect(WIDTH // 2 - 100, HEIGHT // 2 - 40, 200, 50)
Level3_rect = pygame.Rect(WIDTH // 2 - 100, HEIGHT // 2 + 40, 200, 50)
Back2_rect = pygame.Rect(WIDTH // 2 - 100, HEIGHT // 2 + 120, 200, 50)



def draw_levels():
    screen.fill(RED)
    title_text = title_font.render("LEVELS", True, WHITE)
    screen.blit(title_text, title_text.get_rect(center=(WIDTH // 2 , HEIGHT // 4 - 50)))
    draw_button(Level1_rect, "LEVEL 1")
    draw_button(Level2_rect, "LEVEL 2")
    draw_button(Level3_rect, "LEVEL 3")
    draw_button(Back2_rect, "BACK")




# ------------------ GAME VARIABLES ------------------
player = Player()
player_group = pygame.sprite.GroupSingle(player)
stars = pygame.sprite.Group()

score = 0
level = 1
missed = 0
star_speed = 3
spawn_rate = 25
frame_count = 0
star_color = YELLOW
game_state = "menu"   # menu, playing, settings, level, game_over

# ------------------ MAIN LOOP ------------------
running = True
while running:
    clock.tick(60)
    frame_count += 1

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        # MENU EVENTS
        if game_state == "menu":
            if event.type == pygame.MOUSEBUTTONDOWN:
                if start_rect.collidepoint(event.pos):
                    game_state = "playing"
                    score = 0; level = 1; missed = 0
                    stars.empty(); frame_count = 0
                elif exit_rect.collidepoint(event.pos):
                    running = False
                elif settings_rect.collidepoint(event.pos):
                    game_state = "settings"
                elif help_rect.collidepoint(event.pos):
                    game_state = 'help'


        # SETTINGS EVENTS
        elif game_state == "settings":
            if event.type == pygame.MOUSEBUTTONDOWN:
                if Level_rect.collidepoint(event.pos):
                    game_state = "level"
                elif Back_rect.collidepoint(event.pos):
                    game_state = "menu"

        # LEVEL MENU EVENTS
        elif game_state == "level":
            if event.type == pygame.MOUSEBUTTONDOWN:
                if Level1_rect.collidepoint(event.pos):
                    level, star_speed, spawn_rate, star_color = 1, 3, 25, YELLOW
                    game_state = "playing"
                elif Level2_rect.collidepoint(event.pos):
                    level, star_speed, spawn_rate, star_color = 2, 5, 20, RED
                    game_state = "playing"
                elif Level3_rect.collidepoint(event.pos):
                    level, star_speed, spawn_rate, star_color = 3, 7, 15, BLUE
                    game_state = "playing"
                elif Back2_rect.collidepoint(event.pos):
                    game_state = "settings"

        elif game_state == 'help':
            if event.type == pygame.MOUSEBUTTONDOWN:
                if Back3_rect.collidepoint(event.pos):
                    game_state = 'menu'

    # ---------- RENDER STATES ----------
    if game_state == "menu":
        draw_home()

    elif game_state == "settings":
        draw_settings()

    elif game_state == "level":
        draw_levels()

    elif game_state == "playing":
        # Level progression
        if score >= 10 and level == 1:
            level = 2; missed = 0; star_speed = 5; spawn_rate = 20; star_color = RED
        if score >= 25 and level == 2:
            level = 3; missed = 0; star_speed = 7; spawn_rate = 15; star_color = BLUE

        if frame_count % spawn_rate == 0:
            stars.add(Star(star_speed, star_color))

        if score >= 50:
            game_state = 'win'

        player_group.update()
        stars.update()

        for star in pygame.sprite.spritecollide(player, stars, True):
            score += 1

        if (level == 1 and missed == 10) or (level == 2 and missed == 20) or (level == 3 and missed == 30):
            game_state = "game_over"

        screen.fill(WHITE)
        player_group.draw(screen)
        stars.draw(screen)
        screen.blit(font.render(f"Score: {score}", True, BLACK), (10, 10))
        screen.blit(font.render(f"Level: {level}", True, BLACK), (WIDTH-120, 10))

    elif game_state == "game_over":
        screen.fill(BLUE)
        game_over_text = font.render("Game Over! Press ESC for Menu", True, RED)
        screen.blit(game_over_text, game_over_text.get_rect(center=(WIDTH//2, HEIGHT//2)))
        keys = pygame.key.get_pressed()
        if keys[pygame.K_ESCAPE]:
             game_state = "menu"

    elif game_state == 'win':
        screen.fill(PINK)
        win_text = font.render("YOU WON!,Press ESC for Menu", True, RED)
        keys = pygame.key.get_pressed()
        if keys[pygame.K_ESCAPE]:
            game_state = "menu"

    elif game_state == 'help':
        draw_help()
        help_text = font.render("Catch the balls, use arrow keys to move", True, BLACK)
        help_text2 = font.render("Don't miss too many balls or you will lose",True,BLACK)
        help_text3 = font.render("The game gets harder as you beat more levels",True,BLACK)
        screen.blit(help_text, help_text.get_rect(center=(WIDTH // 2, HEIGHT / 3.5)))
        screen.blit(help_text2, help_text2.get_rect(center=(WIDTH // 2, HEIGHT / 2.5)))
        screen.blit(help_text3, help_text2.get_rect(center=(WIDTH // 2, HEIGHT /1.9)))


    pygame.display.flip()

pygame.quit()
sys.exit()
