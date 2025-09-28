import random
import time
import matplotlib.pyplot as plt
from Graph import AdjacencyList, AdjacencyMatrix
from Dijkstra import Dijkstra_A, Dijkstra_B   # Assuming both functions are in Dijkstra.py


# Generate a random dense graph (adjacency matrix)
def generate_matrix_graph(n, edge_prob=0.5, max_w=10):
    g = AdjacencyMatrix(n)
    for i in range(n):
        for j in range(n):
            if i != j and random.random() < edge_prob:
                w = random.randint(1, max_w)
                g.addEdge(i, j, w)
    return g


# Generate a random sparse graph (adjacency list)
def generate_list_graph(n, edge_prob=0.1, max_w=10):
    g = AdjacencyList(n)
    for i in range(n):
        for j in range(n):
            if i != j and random.random() < edge_prob:
                w = random.randint(1, max_w)
                g.addEdge(i, j, w)
    return g


# Test performance for different graph sizes and record results
def test_performance(sizes):
    results_A = []
    results_B = []

    for n in sizes:
        print(f"\n===== Graph size: {n} vertices =====")

        # Dense graph -> adjacency matrix + array-based priority queue
        g_matrix = generate_matrix_graph(n, edge_prob=0.5)
        start_time = time.time()
        Dijkstra_A(g_matrix, 0)
        end_time = time.time()
        t_a = end_time - start_time
        results_A.append(t_a)
        print(f"Dijkstra_A (matrix+array): {t_a:.6f} s")

        # Sparse graph -> adjacency list + min-heap priority queue
        g_list = generate_list_graph(n, edge_prob=0.1)
        start_time = time.time()
        Dijkstra_B(g_list, 0)
        end_time = time.time()
        t_b = end_time - start_time
        results_B.append(t_b)
        print(f"Dijkstra_B (list+heap):   {t_b:.6f} s")

    return results_A, results_B


if __name__ == "__main__":
    random.seed(42)
    sizes = [t for t in range(500, 5001, 500)]
    time_A, time_B = test_performance(sizes)

    # === Visualization ===
    plt.figure(figsize=(8, 6))
    plt.plot(sizes, time_A, marker="o", label="Dijkstra_A (matrix+array)")
    plt.plot(sizes, time_B, marker="s", label="Dijkstra_B (list+heap)")
    plt.xlabel("Graph size (#vertices)")
    plt.ylabel("Running time (seconds)")
    plt.title("Performance Comparison of Dijkstra Implementations")
    plt.legend()
    plt.grid(True)
    plt.tight_layout()
    plt.show()
