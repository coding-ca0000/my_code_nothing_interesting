
use macroquad::prelude::*;

const CELL: f32 = 20.0;
const WIDTH: i32 = 30;
const HEIGHT: i32 = 20;
const SPEED: f32 = 0.12;

#[derive(Clone, Copy, PartialEq)]
enum Direction {
    Up,
    Down,
    Left,
    Right,
}

fn window_conf() -> Conf {
    Conf {
        window_title: "Rust Snake".to_owned(),
        window_width: (WIDTH as f32 * CELL) as i32,
        window_height: (HEIGHT as f32 * CELL) as i32,
        window_resizable: false,
        ..Default::default()
    }
}

fn spawn_food(snake: &[(i32, i32)]) -> (i32, i32) {
    loop {
        let food = (
            macroquad::rand::gen_range(0, WIDTH),
            macroquad::rand::gen_range(0, HEIGHT),
        );

        if !snake.contains(&food) {
            return food;
        }
    }
}

#[macroquad::main(window_conf)]
async fn main() {
    let mut snake = vec![
        (10, 10),
        (9, 10),
        (8, 10),
    ];

    let mut direction = Direction::Right;
    let mut food = spawn_food(&snake);
    let mut score = 0;

    let mut timer = 0.0;
    let mut game_over = false;

    loop {
        // Keyboard controls
        if !game_over {
            if is_key_pressed(KeyCode::Up)
                && direction != Direction::Down
            {
                direction = Direction::Up;
            }

            if is_key_pressed(KeyCode::Down)
                && direction != Direction::Up
            {
                direction = Direction::Down;
            }

            if is_key_pressed(KeyCode::Left)
                && direction != Direction::Right
            {
                direction = Direction::Left;
            }

            if is_key_pressed(KeyCode::Right)
                && direction != Direction::Left
            {
                direction = Direction::Right;
            }
        }

        // Game movement timer
        if !game_over {
            timer += get_frame_time();

            if timer >= SPEED {
                timer = 0.0;

                let (mut x, mut y) = snake[0];

                match direction {
                    Direction::Up => y -= 1,
                    Direction::Down => y += 1,
                    Direction::Left => x -= 1,
                    Direction::Right => x += 1,
                }

                let new_head = (x, y);
                let eating = new_head == food;

                // Check collisions
                let body = if eating {
                    &snake[..]
                } else {
                    &snake[..snake.len() - 1]
                };

                if x < 0
                    || x >= WIDTH
                    || y < 0
                    || y >= HEIGHT
                    || body.contains(&new_head)
                {
                    game_over = true;
                } else {
                    snake.insert(0, new_head);

                    if eating {
                        score += 1;
                        food = spawn_food(&snake);
                    } else {
                        snake.pop();
                    }
                }
            }
        }

        // Draw background
        clear_background(Color::from_rgba(30, 30, 30, 255));

        // Draw food
        draw_rectangle(
            food.0 as f32 * CELL,
            food.1 as f32 * CELL,
            CELL,
            CELL,
            RED,
        );

        // Draw snake
        for (x, y) in &snake {
            draw_rectangle(
                *x as f32 * CELL,
                *y as f32 * CELL,
                CELL - 1.0,
                CELL - 1.0,
                GREEN,
            );
        }

        // Draw score
        draw_text(
            &format!("Score: {}", score),
            10.0,
            20.0,
            22.0,
            WHITE,
        );

        // Game over screen
        if game_over {
            draw_rectangle(
                100.0,
                140.0,
                400.0,
                120.0,
                BLACK,
            );

            draw_text(
                "GAME OVER",
                190.0,
                185.0,
                35.0,
                RED,
            );

            draw_text(
                &format!("Final score: {}", score),
                215.0,
                215.0,
                20.0,
                WHITE,
            );

            draw_text(
                "Press ESC to exit",
                215.0,
                240.0,
                18.0,
                WHITE,
            );
        }

        if is_key_pressed(KeyCode::Escape) {
            break;
        }

        next_frame().await;
    }
}
