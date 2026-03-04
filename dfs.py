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


# ---------- 1️⃣ DFS ----------

def dfs(initial, goal):
    stack = [[initial]]
    visited = set()

    while stack:
        path = stack.pop()
        state = path[-1]

        if state == goal:
            return path

        if state not in visited:
            visited.add(state)

            for successor in get_successors(state):
                new_path = list(path)
                new_path.append(successor)
                stack.append(new_path)

    return None


# ---------- 2️⃣ DEPTH LIMITED SEARCH ----------

def depth_limited_search(state, goal, limit, path=None):
    if path is None:
        path = [state]

    if state == goal:
        return path

    if limit <= 0:
        return None

    for successor in get_successors(state):
        if successor not in path:
            result = depth_limited_search(
                successor,
                goal,
                limit - 1,
                path + [successor]
            )
            if result is not None:
                return result

    return None


# ---------- 3️⃣ ITERATIVE DEEPENING DFS ----------

def iterative_deepening(initial, goal, max_depth):
    for depth in range(max_depth):
        result = depth_limited_search(initial, goal, depth)
        if result is not None:
            return result
    return None


# ---------- MAIN ----------

if __name__ == "__main__":
    initial_state = (3,3,1)
    goal_state = (0,0,0)

    print("DFS Solution:")
    print(dfs(initial_state, goal_state))

    print("\nDepth Limited Search (limit=10):")
    print(depth_limited_search(initial_state, goal_state, 10))

    print("\nIterative Deepening DFS:")
    print(iterative_deepening(initial_state, goal_state, 20))
