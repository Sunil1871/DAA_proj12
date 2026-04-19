INF = float('inf')

def floyd_warshall(n, graph):
    dist = [row[:] for row in graph]

    for k in range(n):
        for i in range(n):
            for j in range(n):
                if dist[i][k] + dist[k][j] < dist[i][j]:
                    dist[i][j] = dist[i][k] + dist[k][j]

    return dist


def print_matrix(dist, labels):
    print("\n[SHORTEST PATH MATRIX]\n")

    # Print column headers
    print("    ", end="")
    for label in labels:
        print(f"{label:>5}", end="")
    print()

    # Print rows
    for i in range(len(dist)):
        print(f"{labels[i]:>3} ", end="")
        for j in range(len(dist)):
            if dist[i][j] == INF:
                print(f"{'INF':>5}", end="")
            else:
                print(f"{dist[i][j]:>5}", end="")
        print()


# -------- MAIN PROGRAM -------- #

n = int(input("Enter number of nodes: "))

# Generate labels A, B, C, D...
labels = [chr(65 + i) for i in range(n)]

print("\nEnter adjacency matrix (use 99999 for INF):")

graph = []
for i in range(n):
    row = list(map(int, input().split()))
    row = [INF if x == 99999 else x for x in row]
    graph.append(row)

result = floyd_warshall(n, graph)

print_matrix(result, labels)