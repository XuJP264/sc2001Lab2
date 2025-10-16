import random
import time
import matplotlib.pyplot as plt
import numpy as np
from Graph import AdjacencyList, AdjacencyMatrix
from Dijkstra import Dijkstra_A, Dijkstra_B


# === Graph Generation Functions ===
def generate_matrix_graph(n, edge_prob, max_w=10):
    """
    Generate a directed weighted graph represented by an adjacency matrix.

    Args:
        n (int): Number of vertices.
        edge_prob (float): Probability that an edge exists between two vertices.
        max_w (int): Maximum possible edge weight.

    Returns:
        AdjacencyMatrix: A randomly generated weighted graph.
    """
    g = AdjacencyMatrix(n)
    for i in range(n):
        for j in range(n):
            if i != j and random.random() < edge_prob:
                g.addEdge(i, j, random.randint(1, max_w))
    return g


def generate_list_graph(n, edge_prob, max_w=10):
    """
    Generate a directed weighted graph represented by an adjacency list.

    Args:
        n (int): Number of vertices.
        edge_prob (float): Probability that an edge exists between two vertices.
        max_w (int): Maximum possible edge weight.

    Returns:
        AdjacencyList: A randomly generated weighted graph.
    """
    g = AdjacencyList(n)
    for i in range(n):
        for j in range(n):
            if i != j and random.random() < edge_prob:
                g.addEdge(i, j, random.randint(1, max_w))
    return g


# === Performance Testing Function ===
def test_sparse_effect(ns, probs):
    """
    Test and compare the performance of two Dijkstra implementations
    (Dijkstra_A using adjacency matrix + array, and Dijkstra_B using
    adjacency list + heap) over different graph sizes and sparsity levels.

    Args:
        ns (list[int]): List of vertex counts to test.
        probs (list[float]): List of edge probabilities to test (graph sparsity).

    Returns:
        tuple[np.ndarray, np.ndarray]: Execution time matrices for Dijkstra_A and Dijkstra_B.
    """
    results_A = np.zeros((len(ns), len(probs)))
    results_B = np.zeros((len(ns), len(probs)))

    for i, n in enumerate(ns):
        # print(f"\n===== Graph size: {n} =====")
        for j, p in enumerate(probs):
            # print(f"  Edge density: {p:.1f}")

            # Dijkstra_A (Adjacency Matrix + Array Implementation)
            g_matrix = generate_matrix_graph(n, edge_prob=p)
            start_time = time.time()
            Dijkstra_A(g_matrix, 0)
            results_A[i, j] = time.time() - start_time

            # Dijkstra_B (Adjacency List + Heap Implementation)
            g_list = generate_list_graph(n, edge_prob=p)
            start_time = time.time()
            Dijkstra_B(g_list, 0)
            results_B[i, j] = time.time() - start_time

    return results_A, results_B


# === Main Program ===
if __name__ == "__main__":
    random.seed(42)  # For reproducibility

    ns = list(range(2, 1000))  # Number of vertices: from 2 to 99
    probs = np.linspace(0.1, 1, 10)  # 10 different sparsity levels (edge probabilities)
    time_A, time_B = test_sparse_effect(ns, probs)

    # === Generate 10 plots, one for each edge probability ===
    for j, p in enumerate(probs):
        plt.figure(figsize=(7, 5))
        plt.plot(ns, time_A[:, j], "o--", label="Dijkstra_A (matrix + array)")
        plt.plot(ns, time_B[:, j], "s-", label="Dijkstra_B (list + heap)")
        plt.xlabel("Number of vertices (n)")
        plt.ylabel("Running time (s)")
        plt.title(f"Dijkstra Performance Comparison (Edge prob={p:.1f})")
        plt.legend()
        plt.grid(True)
        plt.tight_layout()
        plt.savefig(f"Dijkstra_vs_n_p{int(p * 10)}.png")  # Automatically save each plot
        plt.close()  # Close current figure to free memory
