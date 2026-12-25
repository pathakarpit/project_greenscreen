# Segregate even and odd Elements in a Linked List

**Difficulty:** Medium  
**Link:** [https://www.geeksforgeeks.org/segregate-even-and-odd-elements-in-a-linked-list/](https://www.geeksforgeeks.org/segregate-even-and-odd-elements-in-a-linked-list/)

---

## Problem Statement

**Title:** 
Linked List Reorder: Odd and Even Nodes

**Description:**
Given a singly linked list, reorder the nodes so that all odd-numbered nodes come first, followed by all even-numbered nodes. Do this in-place, with O(1) extra space complexity and O(n) time complexity.

**Examples:**
1. Input: 
        1 -> 2 -> 3 -> 4 -> 5
        Output:
        1 -> 3 -> 5 -> 2 -> 4

2. Input: 
        1 -> 2 -> 3 -> 4 -> 5 -> 6
        Output:
        1 -> 3 -> 5 -> 2 -> 4 -> 6

3. Input: 
        1 -> 2 -> 3 -> 4
        Output:
        1 -> 3 -> 2 -> 4

**Constraints:**
1. The linked list nodes contain non-negative integers.
2. The linked list is singly linked, meaning each node only has a reference to the next node in the list.
3. 1 <= N <= 10^5, where N is the number of nodes in the linked list.
