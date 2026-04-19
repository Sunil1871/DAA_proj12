from collections import deque

def topological_sort(n, edges):
    graph = {i: [] for i in range(n)}
    indegree = [0] * n

    # Build graph
    for u, v in edges:
        graph[u].append(v)
        indegree[v] += 1

    # Queue for nodes with no dependency
    q = deque([i for i in range(n) if indegree[i] == 0])

    result = []

    while q:
        node = q.popleft()
        result.append(node)

        for neighbor in graph[node]:
            indegree[neighbor] -= 1
            if indegree[neighbor] == 0:
                q.append(neighbor)

    if len(result) != n:
        print("\n[ERROR] Cycle detected! No valid order.")
    else:
        print("\n[VALID BUILD ORDER]")
        print(result)


# -------- MAIN PROGRAM -------- #

n = int(input("Enter number of nodes: "))
e = int(input("Enter number of dependencies: "))

print("\nEnter dependencies (u v means u → v):")

edges = []
for _ in range(e):
    u, v = map(int, input().split())
    edges.append((u, v))

topological_sort(n, edges)