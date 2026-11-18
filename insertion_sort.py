"""Lecture 1: insertion sort and operation counts."""

from __future__ import annotations
from typing import TypeVar

T = TypeVar("T")


def insertion_sort(values: list[T]) -> tuple[list[T], int, int]:
    """Return (sorted copy, key comparisons, element shifts)."""
    items = values.copy()
    comparisons = 0
    shifts = 0

    for i in range(1, len(items)):
        key = items[i]
        j = i - 1
        while j >= 0:
            comparisons += 1
            if items[j] > key:
                items[j + 1] = items[j]
                shifts += 1
                j -= 1
            else:
                break
        items[j + 1] = key

    return items, comparisons, shifts
