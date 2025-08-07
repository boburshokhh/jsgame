import curses
import random

# Car aesthetics
PLAYER_ART = [
    " o-o ",
    "| > |",
    " o-o "
]
PLAYER_HEIGHT = len(PLAYER_ART)
PLAYER_WIDTH = len(PLAYER_ART[0])

def draw_player(stdscr, y, x):
    for i, line in enumerate(PLAYER_ART):
        stdscr.addstr(y + i, x, line)

def draw_road(stdscr, sh, sw, road_width):
    road_left_x = (sw - road_width) // 2
    road_right_x = road_left_x + road_width
    for y in range(sh):
        stdscr.addstr(y, road_left_x, '|')
        stdscr.addstr(y, road_right_x, '|')

def draw_obstacles(stdscr, obstacles):
    for obs in obstacles:
        stdscr.addstr(obs['y'], obs['x'], 'X')

def main(stdscr):
    # Setup screen
    curses.curs_set(0)
    stdscr.nodelay(1)
    stdscr.timeout(100)

    # Get screen dimensions
    sh, sw = stdscr.getmaxyx()

    # Road setup
    road_width = sw // 2
    road_left_x = (sw - road_width) // 2
    road_right_x = road_left_x + road_width

    # Player setup
    player_y = sh - PLAYER_HEIGHT - 1
    player_x = sw // 2 - PLAYER_WIDTH // 2

    # Game state
    score = 0
    obstacles = []

    # Game loop
    while True:
        key = stdscr.getch()

        # Exit condition
        if key == ord('q'):
            break

        # Player movement
        if key == curses.KEY_UP:
            player_y -= 1
        elif key == curses.KEY_DOWN:
            player_y += 1
        elif key == curses.KEY_LEFT:
            player_x -= 1
        elif key == curses.KEY_RIGHT:
            player_x += 1

        # Boundary checks
        if player_y < 0:
            player_y = 0
        if player_y > sh - PLAYER_HEIGHT:
            player_y = sh - PLAYER_HEIGHT
        if player_x < road_left_x + 1:
            player_x = road_left_x + 1
        if player_x > road_right_x - PLAYER_WIDTH:
            player_x = road_right_x - PLAYER_WIDTH

        # --- Game Logic ---
        # Obstacle generation
        if random.randint(1, 20) == 1:
            obs_x = random.randint(road_left_x + 1, road_right_x - 1)
            obstacles.append({'y': 0, 'x': obs_x})

        # Move obstacles
        for obs in obstacles:
            obs['y'] += 1

        # Collision detection
        collided_obstacles = []
        for obs in obstacles:
            if (player_y <= obs['y'] < player_y + PLAYER_HEIGHT and
                player_x <= obs['x'] < player_x + PLAYER_WIDTH):
                score += 10
                collided_obstacles.append(obs)

        # Update obstacles list
        obstacles = [obs for obs in obstacles if obs not in collided_obstacles and obs['y'] < sh]


        # --- Drawing ---
        stdscr.clear()

        draw_road(stdscr, sh, sw, road_width)
        draw_obstacles(stdscr, obstacles)
        draw_player(stdscr, player_y, player_x)

        # UI Text
        score_text = f"Score: {score}"
        stdscr.addstr(0, 1, score_text)
        instructions_text = "Arrows: Move | q: Quit"
        stdscr.addstr(sh - 1, 1, instructions_text)


        stdscr.refresh()

if __name__ == "__main__":
    try:
        curses.wrapper(main)
    except curses.error as e:
        print(f"Error running curses application: {e}")
        print("Your terminal might be too small to run this game.")
