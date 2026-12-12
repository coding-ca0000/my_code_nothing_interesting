
import tkinter as tk
import random

# Game settings
WIDTH = 600
HEIGHT = 400
SIZE = 20
SPEED = 120

# Colors
BACKGROUND = "#202020"
SNAKE_COLOR = "#00cc66"
FOOD_COLOR = "#ff4444"

# Main window
root = tk.Tk()
root.title("Python Snake")
root.resizable(False, False)

canvas = tk.Canvas(
    root,
    width=WIDTH,
    height=HEIGHT,
    bg=BACKGROUND,
    highlightthickness=0
)
canvas.pack()

# Initial game state
snake = [(100, 100), (80, 100), (60, 100)]
direction = "Right"
next_direction = "Right"

food = None
score = 0
game_over = False


# Create food at a random position
def spawn_food():
    global food

    while True:
        x = random.randrange(0, WIDTH, SIZE)
        y = random.randrange(0, HEIGHT, SIZE)

        if (x, y) not in snake:
            food = (x, y)
            break


# Change snake direction
def change_direction(new_direction):
    global next_direction

    opposites = {
        "Up": "Down",
        "Down": "Up",
        "Left": "Right",
        "Right": "Left"
    }

    if new_direction != opposites[direction]:
        next_direction = new_direction


# Keyboard controls
root.bind("<Up>", lambda e: change_direction("Up"))
root.bind("<Down>", lambda e: change_direction("Down"))
root.bind("<Left>", lambda e: change_direction("Left"))
root.bind("<Right>", lambda e: change_direction("Right"))


# Draw everything
def draw():
    canvas.delete("all")

    # Draw food
    if food:
        x, y = food
        canvas.create_rectangle(
            x, y, x + SIZE, y + SIZE,
            fill=FOOD_COLOR,
            outline=""
        )

    # Draw snake
    for x, y in snake:
        canvas.create_rectangle(
            x, y, x + SIZE, y + SIZE,
            fill=SNAKE_COLOR,
            outline=BACKGROUND
        )

    # Draw score
    canvas.create_text(
        10, 10,
        anchor="nw",
        text=f"Score: {score}",
        fill="white",
        font=("Arial", 14)
    )


# Main game loop
def update():
    global direction, score, game_over

    if game_over:
        return

    direction = next_direction

    # Get current head position
    x, y = snake[0]

    # Move the head
    if direction == "Up":
        y -= SIZE
    elif direction == "Down":
        y += SIZE
    elif direction == "Left":
        x -= SIZE
    elif direction == "Right":
        x += SIZE

    new_head = (x, y)

    # Check wall collision
    if x < 0 or x >= WIDTH or y < 0 or y >= HEIGHT:
        end_game()
        return

    # Check food collision
    eating = new_head == food

    # Check snake collision
    body = snake if eating else snake[:-1]

    if new_head in body:
        end_game()
        return

    # Move snake
    snake.insert(0, new_head)

    if eating:
        score += 1
        spawn_food()
    else:
        snake.pop()

    draw()

    # Schedule next update
    root.after(SPEED, update)


# Game over screen
def end_game():
    global game_over
    game_over = True

    canvas.create_text(
        WIDTH // 2,
        HEIGHT // 2,
        text=f"GAME OVER\nScore: {score}",
        fill="white",
        font=("Arial", 28, "bold"),
        justify="center"
    )


# Start game
spawn_food()
draw()
update()

root.mainloop()
