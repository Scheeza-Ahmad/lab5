graph = {
    'S': {'A': 3, 'C': 2, 'D': 2},
    'A': {},
    'C': {'F': 1},
    'D': {'B': 3, 'G': 8},
    'B': {'E': 2},
    'E': {'G': 2},
    'F': {'E': 0, 'G': 4},
    'G': {}
}

def ucs_max(start, goal):
    cost = 0
    path = [start]
    visited = []
    queue = [cost, path]

    while queue:
        index = 0
        maxIndex = 0
        # ✅ CHANGE #1 — find *maximum* cost index instead of minimum
        while index < len(queue):
            if queue[index] > queue[maxIndex]:
                maxIndex = index
            index += 2

        # ✅ CHANGE #2 — when popping, pop path *after* popping cost (reverse order)
        cost = queue.pop(maxIndex)
        path = queue.pop(maxIndex)   # cost nikalne ke baad path same index pe hai

        last = path[-1]

        if last not in visited:
            visited.append(last)

        if last == goal:
            path.append(str(cost))
            return path

        for child in graph[last]:
            newPath = list(path)
            newPath.append(child)
            queue.append(cost + graph[last][child])
            queue.append(newPath)

print(ucs_max('S', 'G'))
