"""Lecture 3: max-heaps and in-place Heap Sort (0-based indexing)."""

from __future__ import annotations


def max_heapify(items: list[int], heap_size: int, index: int) -> None:
    """Restore the max-heap property below index, iteratively."""
    while True:
        largest = index
        left = 2 * index + 1
        right = 2 * index + 2
        if left < heap_size and items[left] > items[largest]:
            largest = left
        if right < heap_size and items[right] > items[largest]:
            largest = right
        if largest == index:
            return
        items[index], items[largest] = items[largest], items[index]
        index = largest


def build_max_heap(values: list[int]) -> list[int]:
    """Return a max-heap containing the values."""
    heap = values.copy()
    for index in range(len(heap) // 2 - 1, -1, -1):
        max_heapify(heap, len(heap), index)
    return heap


def heap_sort(values: list[int]) -> list[int]:
    """Return an ascending sorted copy using O(1) auxiliary space."""
    items = build_max_heap(values)
    for end in range(len(items) - 1, 0, -1):
        items[0], items[end] = items[end], items[0]
        max_heapify(items, end, 0)
    return items


def insert_max_heap(heap: list[int], value: int) -> list[int]:
    """Return a new max-heap with value inserted."""
    result = heap.copy()
    result.append(value)
    child = len(result) - 1
    while child > 0:
        parent = (child - 1) // 2
        if result[parent] >= result[child]:
            break
        result[parent], result[child] = result[child], result[parent]
        child = parent
    return result
