
import pygame
import math
import random
import sys

# Initialize Pygame
pygame.init()

# Window settings
WIDTH = 1000
HEIGHT = 700

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Water Reflection Brush")

clock = pygame.time.Clock()

# Colors
WHITE = (255, 255, 255)
DARK_BLUE = (5, 38, 65)
PANEL_BLUE = (8, 57, 85)
LIGHT_BLUE = (75, 180, 220)
AQUA = (120, 225, 245)
GOLD = (255, 225, 150)
GREEN = (35, 105, 65)

# Fonts
title_font = pygame.font.SysFont("arial", 30, bold=True)
font = pygame.font.SysFont("arial", 18)
small_font = pygame.font.SysFont("arial", 14)

# Pond canvas
POND = pygame.Rect(35, 145, 930, 460)

# Application state
mode = "LIGHT"
brush_size = 18
drawing = False

reflections = []
ripples = []

running = True


# ----------------------------------
# DRAW TEXT
# ----------------------------------

def draw_text(text, x, y, color=WHITE, font_type=font):

    image = font_type.render(text, True, color)

    screen.blit(image, (x, y))


# ----------------------------------
# DRAW BUTTON
# ----------------------------------

def draw_button(rect, text, active=False):

    color = (25, 135, 115) if active else (15, 85, 115)

    pygame.draw.rect(
        screen,
        color,
        rect,
        border_radius=8
    )

    pygame.draw.rect(
        screen,
        AQUA,
        rect,
        2,
        border_radius=8
    )

    label = font.render(text, True, WHITE)

    screen.blit(
        label,
        label.get_rect(center=rect.center)
    )


# ----------------------------------
# DRAW POND BACKGROUND
# ----------------------------------

def draw_pond():

    for y in range(POND.height):

        ratio = y / POND.height

        red = int(8 + ratio * 5)
        green = int(65 + ratio * 30)
        blue = int(115 - ratio * 20)

        pygame.draw.line(
            screen,
            (red, green, blue),
            (POND.left, POND.top + y),
            (POND.right, POND.top + y)
        )

    # Natural horizontal water lines

    for i in range(35):

        y = POND.top + i * 13

        points = []

        for x in range(POND.left, POND.right, 8):

            wave_y = y + math.sin(
                x * 0.018 + i
            ) * 2

            points.append((x, int(wave_y)))

        if len(points) > 1:

            pygame.draw.lines(
                screen,
                (25, 115, 150),
                False,
                points,
                1
            )

    # Pond border

    pygame.draw.rect(
        screen,
        AQUA,
        POND,
        3,
        border_radius=5
    )


# ----------------------------------
# CREATE LIGHT REFLECTION
# ----------------------------------

def add_reflection(position):

    x, y = position

    stamp = {
        "x": x,
        "y": y,
        "size": brush_size,
        "variation": random.uniform(0.7, 1.3),
        "color": random.choice([
            GOLD,
            (190, 245, 255),
            (120, 220, 240),
            WHITE
        ])
    }

    reflections.append(stamp)


# ----------------------------------
# DRAW LIGHT REFLECTIONS
# ----------------------------------

def draw_reflections():

    for stamp in reflections:

        x = stamp["x"]
        y = stamp["y"]
        size = stamp["size"]

        length = size * stamp["variation"]

        color = stamp["color"]

        pygame.draw.line(
            screen,
            color,
            (x - length, y),
            (x + length, y),
            max(2, size // 5)
        )

        pygame.draw.circle(
            screen,
            WHITE,
            (x, y),
            max(1, size // 8)
        )


# ----------------------------------
# CREATE RIPPLE
# ----------------------------------

def add_ripple(position):

    x, y = position

    ripples.append({
        "x": x,
        "y": y,
        "radius": 3,
        "alpha": 255,
        "speed": random.uniform(1.2, 2.2)
    })


# ----------------------------------
# UPDATE RIPPLE ANIMATION
# ----------------------------------

def update_ripples():

    for ripple in ripples:

        ripple["radius"] += ripple["speed"]

        ripple["alpha"] -= 2

    # Remove completed ripples

    ripples[:] = [
        ripple for ripple in ripples
        if ripple["alpha"] > 0
    ]


# ----------------------------------
# DRAW RIPPLE EFFECTS
# ----------------------------------

def draw_ripples():

    for ripple in ripples:

        radius = int(ripple["radius"])

        alpha = max(
            0,
            min(255, int(ripple["alpha"]))
        )

        ripple_surface = pygame.Surface(
            (radius * 2 + 10, radius * 2 + 10),
            pygame.SRCALPHA
        )

        color = (180, 240, 255, alpha)

        pygame.draw.ellipse(
            ripple_surface,
            color,
            (
                5,
                5,
                radius * 2,
                max(3, radius)
            ),
            2
        )

        pygame.draw.ellipse(
            ripple_surface,
            color,
            (
                5,
                radius // 2 + 5,
                radius * 2,
                max(3, radius)
            ),
            1
        )

        screen.blit(
            ripple_surface,
            (
                ripple["x"] - radius - 5,
                ripple["y"] - radius // 2 - 5
            )
        )


# ----------------------------------
# MAIN INTERFACE
# ----------------------------------

def draw_interface():

    screen.fill(DARK_BLUE)

    # Header

    pygame.draw.rect(
        screen,
        PANEL_BLUE,
        (0, 0, WIDTH, 115)
    )

    title = title_font.render(
        "WATER REFLECTION BRUSH",
        True,
        WHITE
    )

    screen.blit(
        title,
        (35, 20)
    )

    draw_text(
        "Create light reflections and water ripples on an interactive pond",
        37,
        68,
        AQUA,
        small_font
    )

    # Toolbar

    draw_button(
        pygame.Rect(35, 125, 150, 40),
        "Light Brush",
        mode == "LIGHT"
    )

    draw_button(
        pygame.Rect(200, 125, 150, 40),
        "Ripple Brush",
        mode == "RIPPLE"
    )

    draw_button(
        pygame.Rect(365, 125, 120, 40),
        "Size -",
        False
    )

    draw_button(
        pygame.Rect(500, 125, 120, 40),
        "Size +",
        False
    )

    draw_button(
        pygame.Rect(800, 125, 130, 40),
        "Clear Pond",
        False
    )

    # Pond

    draw_pond()

    # Clip effects to pond area

    screen.set_clip(POND)

    draw_reflections()

    draw_ripples()

    screen.set_clip(None)

    # Information

    draw_text(
        "Mode: " + mode,
        40,
        625,
        AQUA
    )

    draw_text(
        "Brush Size: " + str(brush_size),
        280,
        625,
        AQUA
    )

    draw_text(
        "Light Stamps: " + str(len(reflections)),
        500,
        625,
        AQUA
    )

    draw_text(
        "Active Ripples: " + str(len(ripples)),
        730,
        625,
        AQUA
    )

    # Instructions

    draw_text(
        "Left Mouse: Draw | Right Mouse: Create Ripple | C: Clear | +/-: Brush Size | ESC: Exit",
        40,
        665,
        WHITE,
        small_font
    )


# ----------------------------------
# BUTTON ACTIONS
# ----------------------------------

def handle_button_click(position):

    global mode, brush_size

    x, y = position

    if pygame.Rect(35, 125, 150, 40).collidepoint(x, y):

        mode = "LIGHT"

    elif pygame.Rect(200, 125, 150, 40).collidepoint(x, y):

        mode = "RIPPLE"

    elif pygame.Rect(365, 125, 120, 40).collidepoint(x, y):

        brush_size = max(5, brush_size - 3)

    elif pygame.Rect(500, 125, 120, 40).collidepoint(x, y):

        brush_size = min(45, brush_size + 3)

    elif pygame.Rect(800, 125, 130, 40).collidepoint(x, y):

        reflections.clear()
        ripples.clear()


# ----------------------------------
# MAIN GAME LOOP
# ----------------------------------

while running:

    clock.tick(60)

    for event in pygame.event.get():

        if event.type == pygame.QUIT:

            running = False

        # Keyboard controls

        elif event.type == pygame.KEYDOWN:

            if event.key == pygame.K_ESCAPE:

                running = False

            elif event.key == pygame.K_c:

                reflections.clear()
                ripples.clear()

            elif event.key in (
                pygame.K_PLUS,
                pygame.K_EQUALS,
                pygame.K_KP_PLUS
            ):

                brush_size = min(45, brush_size + 3)

            elif event.key in (
                pygame.K_MINUS,
                pygame.K_KP_MINUS
            ):

                brush_size = max(5, brush_size - 3)

        # Mouse press

        elif event.type == pygame.MOUSEBUTTONDOWN:

            position = event.pos

            if event.button == 1:

                if pygame.Rect(
                    35, 125, 895, 40
                ).collidepoint(position):

                    handle_button_click(position)

                elif POND.collidepoint(position):

                    drawing = True

                    if mode == "LIGHT":

                        add_reflection(position)

                    else:

                        add_ripple(position)

            elif event.button == 3:

                if POND.collidepoint(position):

                    add_ripple(position)

        # Mouse release

        elif event.type == pygame.MOUSEBUTTONUP:

            if event.button == 1:

                drawing = False

        # Mouse movement

        elif event.type == pygame.MOUSEMOTION:

            if drawing and POND.collidepoint(event.pos):

                if mode == "LIGHT":

                    if random.random() > 0.35:

                        add_reflection(event.pos)

                elif mode == "RIPPLE":

                    if random.random() > 0.92:

                        add_ripple(event.pos)

    # Update animations

    update_ripples()

    # Draw application

    draw_interface()

    pygame.display.flip()


# ----------------------------------
# EXIT
# ----------------------------------

pygame.quit()
sys.exit()
