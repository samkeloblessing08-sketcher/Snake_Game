# Snake Game (Pygame)

> A classic Snake game built with Python and Pygame, featuring multiple difficulty levels, smooth grid-based movement, and a clean HUD.

![Python](https://img.shields.io/badge/Python-3.8+-blue)
![Pygame](https://img.shields.io/badge/Pygame-2.0+-green)
![License](https://img.shields.io/badge/license-MIT-lightgrey)

## Table of Contents
- [About](#-about)
- [Features](#-features)
- [Tech Stack](#-tech-stack)
- [Installation](#-installation)
- [How to Play](#-how-to-play)
- [Difficulty Levels](#-difficulty-levels)
- [Project Structure](#-project-structure)
- [What Junior Developers Can Learn](#-what-junior-developers-can-learn-from-building-this-game)
- [License](#-license)

---

## About

This is a fully playable Snake game built from scratch using Python and Pygame. The player controls a snake that grows each time it eats food. The game ends when the snake hits a wall or its own body. Speed and difficulty increase as you eat more food, and the goal is to fill the entire board.

It's a great beginner-to-intermediate project for anyone learning game development, event-driven programming, and game loops.

---

## Features

- Smooth grid-based movement: with arrow-key controls
- Score tracking: with a live "Best Score" display
- 5 difficulty levels: that automatically advance as you eat
- Solid wall collision: hitting a wall ends the game
- Win condition: if the snake fills the board, you win!
- Instant restart: with `Enter` or `Space`

---
## Tech Stack

- Language: Python 3.8+
- Library: [Pygame](https://www.pygame.org/) 2.0+
- Architecture: Single-file game loop (event → update → draw)

---

## Installation

### 1. Clone the repository
```bash
git clone https://github.com/samkeloblessing08-sketcher/snake-game.git
cd snake-game
```

### 2. (Optional but recommended) Create a virtual environment
```bash
python -m venv venv
# Windows
venv\Scripts\activate
# macOS / Linux
source venv/bin/activate
```

### 3. Install Pygame
```bash
pip install pygame
```

### 4. Run the game
```bash
python snake.py
```

> The file in this repo is named `import pygame.txt` — rename it to `snake.py` before running, since Python files need the `.py` extension.

---

## How to Play

Key Action

| ⬆️ Arrow Up | Move up |
| ⬇️ Arrow Down | Move down |
| ⬅️ Arrow Left | Move left |
| ➡️ Arrow Right | Move right |
| `Enter` / `Space` | Restart after game over or win |
| `Esc` | Quit |

Rules:
- Eat the red food to grow and gain points.
- Every 5 foods you eat, you level up and the snake gets faster.
- Hitting a wall or yourself ends the game.
- Fill the entire board to win!

---

## Difficulty Levels

| Level | Speed (FPS) | Foods Eaten to Reach |

| Easy: 8, 0

| Normal: 11, 5

| Hard: 14, 10 

| Expert: 18, 15

| Insane: 22,  20 

---

## Project Structure

```
snake-game/
├── snake.py      # Main game file (rename from import pygame.txt)
└── README.md
```


## What Junior Developers Can Learn From Building This Game

This project is a goldmine for beginners. Here's exactly what you could learn by studying or recreating it:

1. The Game Loop (the heart of every game)
You'll understand the classic Event → Update → Draw cycle:
```python
while running:
    for event in pygame.event.get():  # 1. Handle input
    # 2. Update game state
    # 3. Draw everything to the screen
    pygame.display.flip()
    clock.tick(FPS)                    # Control speed
```
This pattern applies to every game engine — Unity, Godot, Unreal and web games.

2. Event-Driven Programming
- How to read keyboard events with `pygame.event.get()`
- How to prevent invalid moves (e.g., the snake can't reverse into itself)
- How to handle restart/quit logic cleanly

3. Using Dictionaries for Game State
Instead of dozens of global variables, the game stores everything in one `state` dict:
```python
{
    "snake": [...],
    "direction": (1, 0),
    "food": (x, y),
    "score": 0,
    "level": 0,
    "alive": True,
}
```
Lesson: Grouping related data makes `reset_game()` trivial — just return a fresh dict.

4. List Manipulation (the snake's body is a list!)
```python
state["snake"].insert(0, new_head)  # grow at front
state["snake"].pop()                # shrink at back
```
This teaches queue behavior (FIFO) — a fundamental data structure concept.

5. Coordinate Math & Grid Systems
```python
cell_x = x * CELL
screen_x = cell_x + CELL // 2
```
You'll learn how to convert between grid coordinates and pixel coordinates, essential for tile-based games like chess, roguelikes, and platformers.

6. Collision Detection (3 types in one project!)
- Wall collision: `if not (0 <= x < COLS ...)`
- Self collision: `if new_head in state["snake"][:-1]`
- Food collision: `if new_head == state["food"]`

The `[:-1]` slice is a subtle but brilliant detail, it lets the snake move into its own tail cell (which moves away that frame). This is a real-world edge case you'd hit in any snake game.

7. Randomness Without Bugs
```python
free = [(x, y) for x in range(COLS) for y in range(ROWS) if (x, y) not in snake]
```
Instead of blind random placement (which could spawn food inside the snake), the code picks from free cells only. Lesson: filter, then randomize.

8. Progressive Difficulty Design
```python
new_level = min(foods_eaten // FOOD_PER_LEVEL, len(LEVELS) - 1)
```
One line of math controls the whole difficulty curve. You'll learn about integer division, clamping with `min()`, and designing smooth difficulty ramps.

9. Drawing Primitives
- `pygame.draw.rect()` — for snake segments
- `pygame.draw.circle()` — for food
- `pygame.draw.line()` — for the grid
- `font.render()` + `blit()` — for text

10. Clean Code Practices
- Named constants (`WIDTH`, `CELL`, `FOOD`) instead of magic numbers
- Small, focused functions (`draw_snake`, `draw_food`, `reset_game`)
- `if __name__ == "__main__"` pattern for entry points
- The `best score` tracked separately from the current score

11. Debugging Tips You'll Need
- The "tail exception" bug: Without `[:-1]`, you'd wrongly detect self-collision when moving into your own tail.
- The "reverse direction" bug: Without the direction checks, pressing Left while moving Right would instantly kill you.
- The "board full" edge case: When `random_food()` returns `None`, you need a win condition — otherwise the game crashes.

12. Stretch Goals (Try These Yourself)
Once you understand the code, challenge yourself:
- High-score persistence — save `best score` to a `highscore.txt` file
- Sound effects — play a beep when eating (`pygame.mixer`)
- Snake eyes & tongue — draw them on the head
- Wrap-around walls — when you exit one side, appear on the other
- AI mode — write a bot that plays the game using BFS pathfinding
- Color themes — add a menu to switch themes
- Pause key — press `P` to pause
- Refactor into classes — turn `Snake`, `Food`, and `Game` into OOP classes


# License:
This project is licensed under the MIT License — free to use, learn from, and modify.

Contact:
Samkelo Blessing:
0659704147
- GitHub: [@samkeloblessing08-sketcher](https://github.com/samkeloblessing08-sketcher)

If this project helped you learn something, give it a star!
