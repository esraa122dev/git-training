"""Lecture 4: graph traversals, topological sorting and Dijkstra."""

from __future__ import annotations
import heapq
from collections import deque
from typing import Hashable, Iterable, Mapping, TypeVar

Node = TypeVar("Node", bound=Hashable)


def bfs(graph: Mapping[Node, Iterable[Node]], start: Node) -> tuple[list[Node], dict[Node, int], dict[Node, Node | None]]:
    """Return (visit order, distances in edges, parent map)."""
    order = [start]
    distance = {start: 0}
    parent: dict[Node, Node | None] = {start: None}
    queue = deque([start])
    while queue:
        node = queue.popleft()
        for neighbor in graph.get(node, ()):
            if neighbor not in distance:
                distance[neighbor] = distance[node] + 1
                parent[neighbor] = node
                order.append(neighbor)
                queue.append(neighbor)
    return order, distance, parent


def dfs(graph: Mapping[Node, Iterable[Node]], start: Node) -> list[Node]:
    """Return a deterministic depth-first visit order using an explicit stack."""
    order: list[Node] = []
    seen = {start}
    stack = [start]
    while stack:
        node = stack.pop()
        order.append(node)
        neighbors = list(graph.get(node, ()))
        for neighbor in reversed(neighbors):
            if neighbor not in seen:
                seen.add(neighbor)
                stack.append(neighbor)
    return order


def connected_components(graph: Mapping[Node, Iterable[Node]]) -> list[list[Node]]:
    """Return connected components of an undirected adjacency-list graph."""
    seen: set[Node] = set()
    components: list[list[Node]] = []
    for start in graph:
        if start not in seen:
            component, _, _ = bfs(graph, start)
            components.append(component)
            seen.update(component)
    return components


def topological_sort(graph: Mapping[Node, Iterable[Node]]) -> list[Node]:
    """Return a topological ordering; raise ValueError if graph has a cycle."""
    state: dict[Node, int] = {}  # 1 = active, 2 = finished
    result: list[Node] = []

    def visit(node: Node) -> None:
        if state.get(node) == 1:
            raise ValueError("A topological order exists only for a DAG")
        if state.get(node) == 2:
            return
        state[node] = 1
        for neighbor in graph.get(node, ()):
            visit(neighbor)
        state[node] = 2
        result.append(node)

    all_nodes = list(graph)
    for neighbors in graph.values():
        for node in neighbors:
            if node not in graph:
                all_nodes.append(node)
    for node in all_nodes:
        visit(node)
    result.reverse()
    return result


def dijkstra(graph: Mapping[Node, Iterable[tuple[Node, float]]], start: Node) -> tuple[dict[Node, float], dict[Node, Node | None]]:
    """Return shortest distances and parents for nonnegative edge weights."""
    distances: dict[Node, float] = {start: 0}
    parents: dict[Node, Node | None] = {start: None}
    heap: list[tuple[float, int, Node]] = [(0, 0, start)]
    sequence = 1

    while heap:
        distance, _, node = heapq.heappop(heap)
        if distance != distances.get(node):
            continue
        for neighbor, weight in graph.get(node, ()):
            if weight < 0:
                raise ValueError("Dijkstra requires nonnegative edge weights")
            candidate = distance + weight
            if candidate < distances.get(neighbor, float("inf")):
                distances[neighbor] = candidate
                parents[neighbor] = node
                heapq.heappush(heap, (candidate, sequence, neighbor))
                sequence += 1
    return distances, parents
