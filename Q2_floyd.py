INF = float('inf')

def floyd_warshall(n, graph):
    dist = [row[:] for row in graph]
    # Matrix to store the next node in the path [cite: 222]
    parent = [[j if graph[i][j] != INF else -1 for j in range(n)] for i in range(n)]

    for k in range(n):
        for i in range(n):
            for j in range(n):
                if dist[i][k] + dist[k][j] < dist[i][j]:
                    dist[i][j] = dist[i][k] + dist[k][j]
                    parent[i][j] = parent[i][k] # Update path [cite: 222]

    return dist, parent

def get_path(u, v, parent, labels):
    if parent[u][v] == -1: return "No Path"
    path = [labels[u]]
    while u != v:
        u = parent[u][v]
        path.append(labels[u])
    return " -> ".join(path)

# -------- MAIN PROGRAM -------- #
n = int(input("Enter number of nodes: "))
labels = [chr(65 + i) for i in range(n)]
print("\nEnter adjacency matrix (99999 for INF):")
graph = []
for i in range(n):
    row = list(map(int, input().split()))
    graph.append([INF if x == 99999 else x for x in row])

dist, parent = floyd_warshall(n, graph)

print("\n[SHORTEST PATH DISTANCES]")
for i in range(n):
    for j in range(n):
        path_str = get_path(i, j, parent, labels)
        d = dist[i][j] if dist[i][j] != INF else "INF"
        print(f"{labels[i]} to {labels[j]}: Cost={d} | Path: {path_str}")