
import heapq

goal = (1, 2, 3,
        4, 5, 6,
        7, 8, 0)

print("Enter the initial state (0 represents blank):")

start = tuple(map(int, input().split()))

def heuristic(state):
    distance = 0

    for i in range(9):
        if state[i] != 0:
            goal_pos = goal.index(state[i])

            x1, y1 = i // 3, i % 3
            x2, y2 = goal_pos // 3, goal_pos % 3

            distance += abs(x1 - x2) + abs(y1 - y2)

    return distance

def get_neighbors(state):
    neighbors = []
    zero = state.index(0)
    row, col = zero // 3, zero % 3

    moves = [(-1, 0), (1, 0),
             (0, -1), (0, 1)]

    for dr, dc in moves:
        r, c = row + dr, col + dc

        if 0 <= r < 3 and 0 <= c < 3:
            new_pos = r * 3 + c

            new_state = list(state)
            new_state[zero], new_state[new_pos] = (
                new_state[new_pos], new_state[zero]
            )

            neighbors.append(tuple(new_state))

    return neighbors

def astar(start):
    pq = []
    heapq.heappush(pq, (heuristic(start), 0, start))

    visited = set()
    parent = {}

    while pq:
        f, g, current = heapq.heappop(pq)

        if current in visited:
            continue

        visited.add(current)

        if current == goal:
            path = []
            while current in parent:
                path.append(current)
                current = parent[current]

            path.append(start)
            return path[::-1]

        for neighbor in get_neighbors(current):
            if neighbor not in visited:
                parent[neighbor] = current
                new_g = g + 1
                new_f = new_g + heuristic(neighbor)

                heapq.heappush(
                    pq, (new_f, new_g, neighbor)
                )

    return None

path = astar(start)

if path:
    print("Solution found!")
    print("Total moves:", len(path) - 1)

    for state in path:
        for i in range(0, 9, 3):
            print(state[i:i+3])
        print()
else:
    print("No solution found")


