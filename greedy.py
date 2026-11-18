"""Lecture 5: representative greedy algorithms."""

from __future__ import annotations
import heapq
from dataclasses import dataclass
from itertools import count
from typing import Hashable, Iterable


def activity_selection(activities: Iterable[tuple[float, float, str]]) -> list[tuple[float, float, str]]:
    """Choose a maximum-size compatible set, greedily by earliest finish."""
    selected = []
    last_finish = float("-inf")
    for activity in sorted(activities, key=lambda item: item[1]):
        start, finish, _ = activity
        if start >= last_finish:
            selected.append(activity)
            last_finish = finish
    return selected


def fractional_knapsack(items: Iterable[tuple[str, float, float]], capacity: float) -> tuple[float, list[tuple[str, float]]]:
    """Items are (name, value, weight); return (total value, chosen fractions)."""
    if capacity < 0:
        raise ValueError("Capacity cannot be negative")
    ranked = sorted(items, key=lambda item: item[1] / item[2], reverse=True)
    total_value = 0.0
    chosen: list[tuple[str, float]] = []
    remaining = capacity
    for name, value, weight in ranked:
        if weight <= 0:
            raise ValueError("Item weights must be positive")
        if remaining <= 0:
            break
        fraction = min(1.0, remaining / weight)
        chosen.append((name, fraction))
        total_value += value * fraction
        remaining -= weight * fraction
    return total_value, chosen


@dataclass
class _HuffmanNode:
    weight: float
    symbol: str | None = None
    left: _HuffmanNode | None = None
    right: _HuffmanNode | None = None


def huffman_codes(frequencies: dict[str, float]) -> tuple[dict[str, str], float]:
    """Return (prefix codes, weighted path length) for symbol frequencies."""
    if not frequencies:
        return {}, 0
    serial = count()
    heap = [(weight, next(serial), _HuffmanNode(weight, symbol)) for symbol, weight in frequencies.items()]
    heapq.heapify(heap)
    while len(heap) > 1:
        weight1, _, left = heapq.heappop(heap)
        weight2, _, right = heapq.heappop(heap)
        parent = _HuffmanNode(weight1 + weight2, None, left, right)
        heapq.heappush(heap, (parent.weight, next(serial), parent))
    root = heap[0][2]
    codes: dict[str, str] = {}

    def walk(node: _HuffmanNode, prefix: str) -> None:
        if node.symbol is not None:
            codes[node.symbol] = prefix or "0"
            return
        if node.left is not None:
            walk(node.left, prefix + "0")
        if node.right is not None:
            walk(node.right, prefix + "1")

    walk(root, "")
    cost = sum(frequencies[symbol] * len(code) for symbol, code in codes.items())
    return codes, cost


def optimal_merge_cost(sizes: Iterable[float]) -> tuple[float, list[tuple[float, float, float]]]:
    """Return (minimum total merge cost, merge steps)."""
    heap = list(sizes)
    heapq.heapify(heap)
    steps: list[tuple[float, float, float]] = []
    total = 0.0
    while len(heap) > 1:
        first = heapq.heappop(heap)
        second = heapq.heappop(heap)
        merged = first + second
        steps.append((first, second, merged))
        total += merged
        heapq.heappush(heap, merged)
    return total, steps


class _DisjointSet:
    def __init__(self, nodes: Iterable[Hashable]):
        self.parent = {node: node for node in nodes}
        self.rank = {node: 0 for node in self.parent}

    def find(self, node):
        if self.parent[node] != node:
            self.parent[node] = self.find(self.parent[node])
        return self.parent[node]

    def union(self, first, second) -> bool:
        root_a, root_b = self.find(first), self.find(second)
        if root_a == root_b:
            return False
        if self.rank[root_a] < self.rank[root_b]:
            root_a, root_b = root_b, root_a
        self.parent[root_b] = root_a
        if self.rank[root_a] == self.rank[root_b]:
            self.rank[root_a] += 1
        return True


def kruskal(nodes: Iterable[Hashable], edges: Iterable[tuple[Hashable, Hashable, float]]) -> tuple[list[tuple[Hashable, Hashable, float]], float]:
    """Return (minimum spanning forest edges, total weight)."""
    node_list = list(nodes)
    sets = _DisjointSet(node_list)
    chosen = []
    total = 0.0
    for first, second, weight in sorted(edges, key=lambda edge: edge[2]):
        if sets.union(first, second):
            chosen.append((first, second, weight))
            total += weight
    return chosen, total


def prim(nodes: Iterable[Hashable], edges: Iterable[tuple[Hashable, Hashable, float]], start: Hashable | None = None) -> tuple[list[tuple[Hashable, Hashable, float]], float]:
    """Return the MST edges and weight for a connected undirected graph."""
    node_list = list(nodes)
    if not node_list:
        return [], 0
    start = node_list[0] if start is None else start
    adjacency = {node: [] for node in node_list}
    for first, second, weight in edges:
        adjacency[first].append((second, weight))
        adjacency[second].append((first, weight))
    visited = {start}
    heap = [(weight, start, neighbor) for neighbor, weight in adjacency[start]]
    heapq.heapify(heap)
    chosen = []
    total = 0.0
    while heap and len(visited) < len(node_list):
        weight, parent, node = heapq.heappop(heap)
        if node in visited:
            continue
        visited.add(node)
        chosen.append((parent, node, weight))
        total += weight
        for neighbor, next_weight in adjacency[node]:
            if neighbor not in visited:
                heapq.heappush(heap, (next_weight, node, neighbor))
    if len(visited) != len(node_list):
        raise ValueError("Prim's algorithm requires a connected graph")
    return chosen, total
