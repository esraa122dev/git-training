"""Run small examples from lectures 1-5."""

from algorithms.divide_conquer import merge_sort, quick_sort
from algorithms.graphs import bfs, dijkstra, topological_sort
from algorithms.greedy import activity_selection, huffman_codes, kruskal, optimal_merge_cost, prim
from algorithms.heaps import build_max_heap, heap_sort, insert_max_heap
from algorithms.insertion_sort import insertion_sort


def main() -> None:
    values = [6, 5, 3, 1, 8, 7, 2, 4]
    print("Lecture 1 - Insertion Sort:", insertion_sort(values))
    print("Lecture 2 - Merge Sort:", merge_sort(values))
    print("Lecture 2 - Quicksort:", quick_sort(values))

    heap_values = [3, 9, 2, 1, 4, 5]
    print("Lecture 3 - Build max heap:", build_max_heap(heap_values))
    print("Lecture 3 - Insert 15:", insert_max_heap([16, 14, 10, 8, 7, 9, 3], 15))
    print("Lecture 3 - Heap Sort:", heap_sort(values))

    undirected = {1: [2, 3], 2: [1, 4], 3: [1, 4], 4: [2, 3, 5], 5: [4]}
    print("Lecture 4 - BFS:", bfs(undirected, 1))
    dag = {1: [2, 3], 2: [4], 3: [4], 4: [5], 5: []}
    print("Lecture 4 - Topological order:", topological_sort(dag))
    weighted = {"A": [("B", 4), ("C", 1)], "B": [("D", 1)], "C": [("B", 2), ("D", 5)], "D": []}
    print("Lecture 4 - Dijkstra:", dijkstra(weighted, "A"))

    activities = [(8, 10, "a1"), (9, 11, "a2"), (10, 12, "a3"), (11, 13, "a4"),
                  (12, 14, "a5"), (9, 14, "a6"), (13, 16, "a7"), (14, 16, "a8")]
    print("Lecture 5 - Activity selection:", activity_selection(activities))
    print("Lecture 5 - Optimal merge:", optimal_merge_cost([3, 5, 7, 9]))
    codes, cost = huffman_codes({"L": 40, "B": 25, "S": 15, "Q": 12, "X": 8})
    print("Lecture 5 - Huffman codes/cost:", codes, cost)
    network = [("A", "B", 4), ("A", "C", 3), ("B", "C", 1), ("B", "D", 2), ("C", "D", 4)]
    print("Lecture 5 - Kruskal MST:", kruskal(["A", "B", "C", "D"], network))
    print("Lecture 5 - Prim MST:", prim(["A", "B", "C", "D"], network, "A"))


if __name__ == "__main__":
    main()
