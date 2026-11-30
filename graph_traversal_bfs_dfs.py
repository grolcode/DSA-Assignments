
from collections import deque

adj2 = {
    "A": ["B", "C"],
    "B": ["A", "D", "E"],
    "C": ["A", "F", "G"],
    "D": ["B"],
    "E": ["B"],
    "F": ["C"],
    "G": ["C"]
}



def bfs(adj, start):
    visited, order = {start}, []
    queue = deque([start])

    while queue:
        u = queue.popleft()
        order.append(u)

        for w in adj[u]:
            if w not in visited:
                visited.add(w)
                queue.append(w)

    return order


def dfs_recursive(adj, v, visited=None):
    if visited is None:
        visited = []

    visited.append(v)

    for w in adj[v]:
        if w not in visited:
            dfs_recursive(adj, w, visited)

    return visited


print("BFS:", " ".join(bfs(adj2, "A")))
print("DFS:", " ".join(dfs_recursive(adj2, "A")))
