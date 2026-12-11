# Segregate even and odd Elements in a Linked List

**Difficulty:** Medium  
**Link:** [https://www.geeksforgeeks.org/segregate-even-and-odd-elements-in-a-linked-list/](https://www.geeksforgeeks.org/segregate-even-and-odd-elements-in-a-linked-list/)

---

## Problem Statement

**Title:** Move Even Nodes to the Front of a Linked List

**Description:** Given a linked list, move all even nodes to the front of the list while maintaining the relative order of even and odd nodes. If there are no even nodes, return the original list.

**Examples:**

1.  Input: `1 -> 2 -> 3 -> 4 -> 5`
    Output: `2 -> 4 -> 1 -> 3 -> 5`
2.  Input: `1 -> 3 -> 5`
    Output: `1 -> 3 -> 5` (no even nodes)
3.  Input: `2 -> 4 -> 6`
    Output: `2 -> 4 -> 6` (all nodes are even)

**Constraints:**

*   The linked list may be empty.
*   Each node in the linked list has a `data` attribute representing the node's value.
*   The linked list is represented as a sequence of nodes, where each node points to the next node in the list.
*   The problem assumes that the linked list is represented using a `Node` struct or class with the `data` attribute.
