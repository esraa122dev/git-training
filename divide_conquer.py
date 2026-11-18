"""Lecture 2: Merge Sort and last-element-pivot Quicksort."""

from __future__ import annotations
from typing import TypeVar

T = TypeVar("T")


def merge_sort(values: list[T]) -> list[T]:
    """Return a stable sorted copy using divide and conquer."""
    if len(values) <= 1:
        return values.copy()

    mid = len(values) // 2
    left = merge_sort(values[:mid])
    right = merge_sort(values[mid:])
    return _merge(left, right)


def _merge(left: list[T], right: list[T]) -> list[T]:
    merged: list[T] = []
    i = j = 0
    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            merged.append(left[i])
            i += 1
        else:
            merged.append(right[j])
            j += 1
    return merged + left[i:] + right[j:]


def quick_sort(values: list[T]) -> list[T]:
    """Return a sorted copy using Lomuto partition and the last item as pivot."""
    items = values.copy()

    def partition(lo: int, hi: int) -> int:
        pivot = items[hi]
        boundary = lo - 1
        for current in range(lo, hi):
            if items[current] <= pivot:
                boundary += 1
                items[boundary], items[current] = items[current], items[boundary]
        pivot_index = boundary + 1
        items[pivot_index], items[hi] = items[hi], items[pivot_index]
        return pivot_index

    def sort(lo: int, hi: int) -> None:
        if lo < hi:
            pivot_index = partition(lo, hi)
            sort(lo, pivot_index - 1)
            sort(pivot_index + 1, hi)

    sort(0, len(items) - 1)
    return items
