# Import Nessesary Libraries
import pygame
import pygame_gui
import math
pygame.init()
# Screen Setup
screen = pygame.display.set_mode((1200, 1200))
pygame.display.set_caption("Projectile Motion")
trail = []
object_1 = pygame.Rect(300, 580, 20, 20)
objects = [pygame.Rect(-10000, 999, 20000, 1)]
frames = 150
# Physics Basic Variable Setup
wind = 6
wind_dir = 1 
wind *= wind_dir
yvel = -3.5
xvel = wind
gravity = 3 / frames
frame_count = 0
running = True
clock = pygame.time.Clock()
manager = pygame_gui.UIManager((1200, 1200))
font = pygame.font.SysFont("Impact", 30)
colliding = False
font_2 = pygame.font.SysFont("Impact", 15)
font_3 = pygame.font.SysFont("microsoftsansserif", 15)
follower = pygame.Rect(0, 0, 20, 20)
rerun_button = pygame.Rect(800, 800, 60, 40)
init_x_entry_line = pygame_gui.elements.UITextEntryLine(relative_rect=pygame.Rect(700, 250, 70, 50), manager=manager, object_id="#init_x_text_entry")
init_y_entry_line = pygame_gui.elements.UITextEntryLine(relative_rect=pygame.Rect(700, 415, 70, 50), manager=manager, object_id="#init_y_text_entry")
init_x = wind
init_y = -3.5

def draw_text(text, font, color, x, y):
    global screen
    img = font.render(text, True, color)
    screen.blit(img, (x, y))


while running:
    # Used to avoid subpixel movements
    frame_count += 1
    screen.fill((255, 255, 255))
    pygame.draw.rect(screen, (255, 0, 0), object_1)
    clock.tick(frames)
    # Draw Trail
    for circle in trail:
        pygame.draw.circle(screen, (0, 255, 0), (circle["x"], circle["y"]), 2)
    for o in objects:
        pygame.draw.rect(screen, (0, 0, 255), o)
        if object_1.colliderect(o):
            colliding = True
            yvel = 0
            xvel = 0
            object_1.bottom = o.top
    # Invisible Hitbox To Check For Collisions With The Mouse
    follower.x, follower.y = pygame.mouse.get_pos()
    # Check If The Ball Has Touched The Ground
    if colliding:
        draw_text(str("X TRAVELED IN PIXELS: " + str(abs(object_1.x - 0)) + "\nY TRAVELED IN PIXELS: " + str(abs(object_1.y - 580))), font_2, (0, 0, 255), 600, 0)
        draw_text("Note: Distance is being recorded from starting point", font_3, (255, 0, 0), 600, 75)
    # Apply Gravity
    if not colliding:
        yvel += gravity
    if frame_count % 5 == 0 and not colliding:
        object_1.x += xvel
    pygame.draw.rect(screen, (255, 0, 0), rerun_button)
    # Apply YVEL
    object_1.y += yvel
    draw_text("YVEL: " + str(round(yvel, 2) * 150), font, (0, 0, 0), 0, 100)
    draw_text("XVEL: " + str(round(xvel, 2) * 150), font, (0, 0, 0), 0, 200)
    if frame_count % 10 == 0:
        trail.append({"x": object_1.x + 10, "y": object_1.y + 10})
    # Event Handler
    for event in pygame.event.get():
        manager.process_events(event)
        if event.type == pygame.QUIT:
            running = False
        # Manage Input Boxes
        if event.type == pygame_gui.UI_TEXT_ENTRY_FINISHED:
            if event.ui_object_id == "#init_x_text_entry":
                init_x = int(event.text)
                init_x_entry_line.set_text("")
                init_x_entry_line.focus()
            if event.ui_object_id == "#init_y_text_entry":
                init_y = -int(event.text)
                init_y_entry_line.set_text("")
                init_y_entry_line.focus()
        if event.type == pygame.MOUSEBUTTONDOWN:
            if event.button == 1 and follower.colliderect(rerun_button):
                object_1.x = 300
                object_1.y = 580
                yvel = -3.5
                colliding = False
                xvel = init_x
                yvel = init_y
                trail = []
    # Update UI Manager
    manager.update(frames / 1000)
    manager.draw_ui(screen)
    draw_text("Constant x velocity of ball", font, (0, 255, 255), 700, 300)
    draw_text("Note: You must press enter for the prompt to register", font_2, (0, 0, 0), 700, 370)
    draw_text("Note: Input is scaled by 150", font_2, (0, 0, 0), 700, 345)
    draw_text("Initial y velocity of ball", font, (0, 255, 255), 700, 465)
    draw_text("Note: You must press enter for the prompt to register", font_2, (0, 0, 0), 700, 530)
    draw_text("Note: Input is scaled by 150", font_2, (0, 0, 0), 700, 500)
    draw_text("Rerun", font_2, (0, 0, 0), 805, 805)
    pygame.display.update()

pygame.quit()
