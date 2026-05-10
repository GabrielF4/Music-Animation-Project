import pygame
import math

WIDTH = 1200
HEIGHT = 700
BPM = 140
FPS = 60
TWO_PI = math.pi * 2

def init_pygame():
    pygame.init()
    pygame.mixer.init()
    pygame.mixer.music.load("assets/music/music.mp3")
    pygame.mixer.music.play(loops=-1)
    pygame.display.set_caption("Music Animation Tool")
    screen = pygame.display.set_mode((WIDTH, HEIGHT))
    clock = pygame.time.Clock()

    return screen, clock

def draw_logs(beats, trigger):
    text_surface_beats = log_font.render(f"Beats: {int(beats)}", True, (255, 255, 255))
    text_surface_trigger = log_font.render(f"Trigger: {"BOOOOOM" if trigger else 0}", True, (255, 255, 255))
    screen.blit(text_surface_beats, (10, 10))
    screen.blit(text_surface_trigger, (10, 40))

def set_title(text):
    title_font = pygame.font.Font("assets/fonts/TitilliumWeb-Bold.ttf", 96)
    title_surface = title_font.render(text, True, "white")
    title_rect = title_surface.get_rect(center = (WIDTH/2, HEIGHT/2))

    return title_surface, title_rect


def draw_title(title_surface, title_rect):
    screen.blit(title_surface, title_rect)

def draw_corner_images(image, image_width, image_height, image_corner_margin):
    screen.blit(image, (image_corner_margin, image_corner_margin))
    screen.blit(image, (WIDTH - image_width - image_corner_margin, image_corner_margin))
    screen.blit(image, (WIDTH - image_width - image_corner_margin, HEIGHT - image_height - image_corner_margin))
    screen.blit(image, (image_corner_margin, HEIGHT - image_height - image_corner_margin))

screen, clock = init_pygame()
title_surface, title_rect = set_title("FEVER - NO!SE")

x = 0
running = True
rect_margin = 10
circle_color = (100, 0, 0)
circles_depth = 29
image_width = 100
image_height = 100
image_corner_margin = 20

log_font = pygame.font.Font(None, 24)

image = pygame.image.load("assets/images/image.png").convert()
image = pygame.transform.scale(image, (image_width, image_height))

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    x+=1
    beats = x/(FPS * 60) * BPM
    seconds = x/FPS
    trigger = math.cos(beats * TWO_PI) > 0.8 and math.sin(beats * TWO_PI) >= 0
    circle_radius = WIDTH/4 + 20 * abs(math.sin(beats * math.pi))

    screen.fill("black")
    if(trigger):
        grey_intensity = math.cos(beats * TWO_PI) * 100
        screen.fill((grey_intensity,grey_intensity,grey_intensity))
        pygame.draw.rect(screen, (50, 50, 50), (rect_margin, rect_margin, WIDTH - rect_margin * 2, HEIGHT - rect_margin * 2))
        draw_corner_images(image, image_width, image_height, image_corner_margin)

    for i in range(1, circles_depth):
        pygame.draw.circle(screen, circle_color if i%2 == 1 else (0,0,0), (WIDTH/2, HEIGHT/2), circle_radius/i)
    
    draw_logs(beats, trigger)
    draw_title(title_surface, title_rect)

    pygame.display.flip()

    clock.tick(FPS)

pygame.quit()