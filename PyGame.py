import pygame
import random

pygame.init()

# --- Setup ---
WIDTH, HEIGHT = 600, 600
CELL = 20
COLS, ROWS = WIDTH // CELL, HEIGHT // CELL

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Snake Game")
clock = pygame.time.Clock()
font = pygame.font.SysFont("consolas", 22)
big_font = pygame.font.SysFont("consolas", 40, bold=True)

# Colors
BG = (20, 20, 25)
SNAKE_HEAD = (80, 220, 100)
SNAKE_BODY = (40, 160, 70)
FOOD = (230, 70, 70)
TEXT = (230, 230, 230)
GRID = (35, 35, 45)

# --- Difficulty levels ---
# Each level: (name, starting FPS / speed)
LEVELS = [
    ("Easy",   8),
    ("Normal", 11),
    ("Hard",   14),
    ("Expert", 18),
    ("Insane", 22),
]
FOOD_PER_LEVEL = 5   # eat this many foods to advance a level


def random_food(snake):
    """Return a random free cell (not occupied by the snake)."""
    free = [(x, y) for x in range(COLS) for y in range(ROWS)
            if (x, y) not in snake]
    if not free:
        return None  # board full -> win
    return random.choice(free)


def reset_game():
    start = [(10, 10), (9, 10), (8, 10)]
    return {
        "snake": list(start),
        "direction": (1, 0),
        "food": random_food(start),
        "score": 0,
        "level": 0,
        "foods_eaten": 0,
        "alive": True,
        "won": False,
    }


def draw_grid():
    for x in range(0, WIDTH, CELL):
        pygame.draw.line(screen, GRID, (x, 0), (x, HEIGHT))
    for y in range(0, HEIGHT, CELL):
        pygame.draw.line(screen, GRID, (0, y), (WIDTH, y))


def draw_snake(snake):
    for i, (x, y) in enumerate(snake):
        color = SNAKE_HEAD if i == 0 else SNAKE_BODY
        rect = pygame.Rect(x * CELL, y * CELL, CELL, CELL)
        pygame.draw.rect(screen, color, rect, border_radius=4)


def draw_food(food):
    if food is None:
        return
    cx = food[0] * CELL + CELL // 2
    cy = food[1] * CELL + CELL // 2
    pygame.draw.circle(screen, FOOD, (cx, cy), CELL // 2 - 2)


def draw_hud(state, best):
    level_name = LEVELS[state["level"]][0]
    hud = font.render(
        f"Score: {state['score']}   Level: {level_name}   Best: {best}",
        True, TEXT)
    screen.blit(hud, (10, 8))


def draw_center_message(lines, color=TEXT):
    y = HEIGHT // 2 - len(lines) * 22
    for i, line in enumerate(lines):
        surf = big_font.render(line, True, color)
        rect = surf.get_rect(center=(WIDTH // 2, y + i * 50))
        screen.blit(surf, rect)


def main():
    state = reset_game()
    best_score = 0
    running = True

    while running:
        # --- Event handling ---
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

            if event.type == pygame.KEYDOWN:
                # Restart on game over / win
                if not state["alive"] or state["won"]:
                    if event.key in (pygame.K_RETURN, pygame.K_SPACE):
                        state = reset_game()
                    elif event.key == pygame.K_ESCAPE:
                        running = False
                    continue

                d = state["direction"]
                if event.key == pygame.K_UP and d != (0, 1):
                    state["direction"] = (0, -1)
                elif event.key == pygame.K_DOWN and d != (0, -1):
                    state["direction"] = (0, 1)
                elif event.key == pygame.K_LEFT and d != (1, 0):
                    state["direction"] = (-1, 0)
                elif event.key == pygame.K_RIGHT and d != (-1, 0):
                    state["direction"] = (1, 0)

        # --- Update (only while alive) ---
        if state["alive"] and not state["won"]:
            dx, dy = state["direction"]
            hx, hy = state["snake"][0]
            new_head = (hx + dx, hy + dy)

            # Wall collision (walls are solid -> game over)
            if not (0 <= new_head[0] < COLS and 0 <= new_head[1] < ROWS):
                state["alive"] = False
                best_score = max(best_score, state["score"])
            # Self collision (allow moving into the current tail cell,
            # which will move away this frame)
            elif new_head in state["snake"][:-1]:
                state["alive"] = False
                best_score = max(best_score, state["score"])
            else:
                state["snake"].insert(0, new_head)

                if new_head == state["food"]:
                    state["score"] += 1
                    state["foods_eaten"] += 1
                    state["food"] = random_food(state["snake"])

                    if state["food"] is None:
                        state["won"] = True
                        best_score = max(best_score, state["score"])

                    # Level up every FOOD_PER_LEVEL foods
                    new_level = min(
                        state["foods_eaten"] // FOOD_PER_LEVEL,
                        len(LEVELS) - 1)
                    state["level"] = new_level
                else:
                    state["snake"].pop()  # not eating -> remove tail

        # --- Draw ---
        screen.fill(BG)
        draw_grid()
        draw_food(state["food"])
        draw_snake(state["snake"])
        draw_hud(state, best_score)

        if not state["alive"]:
            draw_center_message(
                ["GAME OVER",
                 f"Score: {state['score']}",
                 "Press ENTER to restart"],
                color=(255, 120, 120))
        elif state["won"]:
            draw_center_message(
                ["YOU WIN!",
                 f"Final Score: {state['score']}",
                 "Press ENTER to play again"],
                color=(120, 255, 140))

        pygame.display.flip()

        # Speed depends on the current level
        clock.tick(LEVELS[state["level"]][1])

    pygame.quit()


if __name__ == "__main__":
    main()