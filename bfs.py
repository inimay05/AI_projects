from collections import deque

# ---------- COMMON FUNCTIONS ----------

def is_valid(state):
    m_left, c_left, boat = state
    m_right = 3 - m_left
    c_right = 3 - c_left

    if m_left < 0 or c_left < 0 or m_left > 3 or c_left > 3:
        return False

    if (m_left > 0 and c_left > m_left):
        return False

    if (m_right > 0 and c_right > m_right):
        return False

    return True


def get_successors(state):
    m_left, c_left, boat = state
    moves = [(1,0),(2,0),(0,1),(0,2),(1,1)]
    successors = []

    for m, c in moves:
        if boat == 1:
            new_state = (m_left - m, c_left - c, 0)
        else:
            new_state = (m_left + m, c_left + c, 1)

        if is_valid(new_state):
            successors.append(new_state)

    return successors


# ---------- BFS IMPLEMENTATION ----------

def bfs(initial, goal):
    queue = deque([[initial]])
    visited = set()

    while queue:
        path = queue.popleft()
        state = path[-1]

        if state == goal:
            return path

        if state not in visited:
            visited.add(state)

            for successor in get_successors(state):
                new_path = list(path)
                new_path.append(successor)
                queue.append(new_path)

    return None


# ---------- MAIN ----------

if __name__ == "__main__":
    initial_state = (3,3,1)
    goal_state = (0,0,0)

    solution = bfs(initial_state, goal_state)

    print("BFS Solution Path:")
    print(solution)
