import heapq
import random

SIZE = 20  # smaller for demo, say scalable to 70x70

# Generate grid with obstacles
def generate_grid(density=0.2):
    grid = [[0 for _ in range(SIZE)] for _ in range(SIZE)]
    for i in range(SIZE):
        for j in range(SIZE):
            if random.random() < density:
                grid[i][j] = 1
    return grid


def heuristic(a, b):
    return abs(a[0] - b[0]) + abs(a[1] - b[1])


def astar(grid, start, goal):
    pq = [(0, start)]
    visited = set()
    parent = {}

    cost = {start: 0}

    while pq:
        _, current = heapq.heappop(pq)

        if current == goal:
            break

        visited.add(current)

        for dx, dy in [(1,0),(-1,0),(0,1),(0,-1)]:
            nx, ny = current[0] + dx, current[1] + dy

            if 0 <= nx < SIZE and 0 <= ny < SIZE and grid[nx][ny] == 0:
                new_cost = cost[current] + 1

                if (nx, ny) not in cost or new_cost < cost[(nx, ny)]:
                    cost[(nx, ny)] = new_cost
                    priority = new_cost + heuristic((nx, ny), goal)
                    heapq.heappush(pq, (priority, (nx, ny)))
                    parent[(nx, ny)] = current

    path = []
    cur = goal
    while cur in parent:
        path.append(cur)
        cur = parent[cur]

    return path[::-1]


if __name__ == "__main__":
    grid = generate_grid(0.2)
    start = (0, 0)
    goal = (SIZE-1, SIZE-1)

    path = astar(grid, start, goal)

    print("Path:", path)
    print("Path length:", len(path))