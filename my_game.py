from graphics import *
import random
import time
import math

# =====================
# CONSTANTS
# =====================
WIDTH = 700
HEIGHT = 500

BALL_RADIUS = 10
BULLET_RADIUS = 4

BULLET_SPEED = 28          # increased speed
INITIAL_BALL_SPEED = 2
BALL_SPEED_INCREASE = 0.4
SPEED_INCREASE_TIME = 6

SPAWN_INTERVAL = 1.4
MAX_MISSES = 30

AIM_STEP = 5
MAX_ANGLE = 60

# =====================
# COLLISION CHECK
# =====================
def collide(ball, bullet):
    dx = ball["shape"].center.x - bullet["shape"].center.x
    dy = ball["shape"].center.y - bullet["shape"].center.y
    return (dx*dx + dy*dy) ** 0.5 <= BALL_RADIUS + BULLET_RADIUS

# =====================
# DRAW SKELETON PLAYER
# =====================
def draw_skeleton(win, x, y, direction):
    player = {}

    # Head
    head = Circle(Point(x, y - 30), 9)
    head.setFill("white")
    head.draw(win)

    # Body
    body = Line(Point(x, y - 20), Point(x, y + 25))
    body.draw(win)

    # Legs
    leg1 = Line(Point(x, y + 25), Point(x - 10, y + 50))
    leg2 = Line(Point(x, y + 25), Point(x + 10, y + 50))
    leg1.draw(win)
    leg2.draw(win)

    # Arms
    arm_back = Line(Point(x, y - 5), Point(x + direction * 10, y))
    arm_front = Line(Point(x, y), Point(x + direction * 16, y))
    arm_back.draw(win)
    arm_front.draw(win)

    # Shotgun (initial)
    gun = Line(
        Point(x + direction * 16, y),
        Point(x + direction * 45, y)
    )
    gun.draw(win)

    player["gun"] = gun
    return player

# =====================
# UPDATE GUN AIM
# =====================
def update_gun_aim(win, player, x, y, angle, direction):
    win.canvas.delete(player["gun"].id)

    rad = math.radians(angle)
    gx = x + direction * 45 * math.cos(rad)
    gy = y - 45 * math.sin(rad)

    gun = Line(
        Point(x + direction * 16, y),
        Point(gx, gy)
    )
    gun.draw(win)
    player["gun"] = gun

# =====================
# MAIN GAME
# =====================
def run_game():
    win = GraphWin("Side Ball Shooter", WIDTH, HEIGHT)

    # Player side
    side = random.choice(["left", "right"])
    if side == "left":
        player_x = 40
        direction = 1
    else:
        player_x = WIDTH - 40
        direction = -1

    player_y = HEIGHT // 2
    player = draw_skeleton(win, player_x, player_y, direction)

    aim_angle = 0
    paused = False

    score = 0
    missed = 0

    score_text = Text(Point(WIDTH//2, 20), f"Score: {score}")
    score_text.draw(win)

    miss_text = Text(Point(WIDTH - 120, 20), f"Missed: {missed}/30")
    miss_text.draw(win)

    bullets = []
    balls = []

    ball_speed = INITIAL_BALL_SPEED
    last_speed_up = time.time()
    last_spawn = time.time()

    # =====================
    # GAME LOOP
    # =====================
    while True:
        win.update()
        time.sleep(0.03)
        win.canvas.focus_set()

        key = win.checkKey()

        # Pause / Resume
        if key in ("p", "P"):
            paused = not paused

        if paused:
            continue

        # Aim control
        if key == "Up" and aim_angle < MAX_ANGLE:
            aim_angle += AIM_STEP
        if key == "Down" and aim_angle > -MAX_ANGLE:
            aim_angle -= AIM_STEP

        update_gun_aim(win, player, player_x, player_y, aim_angle, direction)

        # Shoot
        if key == "space":
            rad = math.radians(aim_angle)
            dx = math.cos(rad) * BULLET_SPEED * direction
            dy = -math.sin(rad) * BULLET_SPEED

            start_x = player_x + direction * 45 * math.cos(rad)
            start_y = player_y - 45 * math.sin(rad)

            bullet = {
                "shape": Circle(Point(start_x, start_y), BULLET_RADIUS),
                "dx": dx,
                "dy": dy
            }
            bullet["shape"].setFill("black")
            bullet["shape"].draw(win)
            bullets.append(bullet)

        # Increase ball speed
        if time.time() - last_speed_up > SPEED_INCREASE_TIME:
            ball_speed += BALL_SPEED_INCREASE
            last_speed_up = time.time()

        # Spawn balls
        if time.time() - last_spawn > SPAWN_INTERVAL:
            x = random.randint(80, WIDTH - 80)
            ball = {
                "shape": Circle(Point(x, 0), BALL_RADIUS)
            }
            ball["shape"].setFill("red")
            ball["shape"].draw(win)
            balls.append(ball)
            last_spawn = time.time()

        # Move bullets
        for bullet in bullets[:]:
            bullet["shape"].move(bullet["dx"], bullet["dy"])
            p = bullet["shape"].center
            if p.x < 0 or p.x > WIDTH or p.y < 0 or p.y > HEIGHT:
                win.canvas.delete(bullet["shape"].id)
                bullets.remove(bullet)

        # Move balls
        for ball in balls[:]:
            ball["shape"].move(0, ball_speed)
            if ball["shape"].center.y > HEIGHT:
                win.canvas.delete(ball["shape"].id)
                balls.remove(ball)
                missed += 1
                miss_text.setText(f"Missed: {missed}/10")
                if missed >= MAX_MISSES:
                    game_over(win, score)
                    return

        # Collisions
        for ball in balls[:]:
            for bullet in bullets[:]:
                if collide(ball, bullet):
                    win.canvas.delete(ball["shape"].id)
                    win.canvas.delete(bullet["shape"].id)
                    balls.remove(ball)
                    bullets.remove(bullet)
                    score += 1
                    score_text.setText(f"Score: {score}")
                    break

# =====================
# GAME OVER
# =====================
def game_over(win, score):
    msg = Text(Point(WIDTH//2, HEIGHT//2 - 30), "GAME OVER")
    msg.setSize(24)
    msg.draw(win)

    sc = Text(Point(WIDTH//2, HEIGHT//2), f"Final Score: {score}")
    sc.draw(win)

    info = Text(Point(WIDTH//2, HEIGHT//2 + 40), "Press R to Retry or Q to Quit")
    info.draw(win)

    while True:
        win.update()
        key = win.checkKey()
        if key in ("r", "R"):
            win.close()
            run_game()
            return
        if key in ("q", "Q"):
            win.close()
            return

# =====================
# START GAME
# =====================
run_game()
