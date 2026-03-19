import random
from ugv_static import astar, generate_grid, SIZE

def dynamic_navigation():
    grid = generate_grid(0.2)
    start = (0, 0)
    goal = (SIZE-1, SIZE-1)

    current = start
    path = astar(grid, current, goal)

    while current != goal:
        if not path:
            print("No path found")
            return

        next_step = path.pop(0)

        # randomly add obstacle
        if random.random() < 0.2:
            x, y = next_step
            grid[x][y] = 1
            print("Obstacle appeared! Recalculating path...")
            path = astar(grid, current, goal)
            continue

        current = next_step
        print("Moving to:", current)

    print("Reached Goal!")


if __name__ == "__main__":
    dynamic_navigation()