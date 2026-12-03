# Segregate even and odd Elements in a Linked List

**Difficulty:** Medium  
**Link:** [https://www.geeksforgeeks.org/segregate-even-and-odd-elements-in-a-linked-list/](https://www.geeksforgeeks.org/segregate-even-and-odd-elements-in-a-linked-list/)

---

## Problem Statement

**Title:** Segregate Even and Odd Nodes in a Linked List

**Description:** Given a singly linked list, rearrange the list in place so that all nodes containing even values appear before nodes containing odd values. Return the head of the modified linked list. Note that the relative order of the even nodes and the odd nodes should remain unchanged.

**Examples:**

1. Input: `8 -> 2 -> 4 -> 6 -> 17 -> 15 -> 9`
Output: `8 -> 2 -> 4 -> 6 -> 17 -> 15 -> 9`
Explanation: Since 8, 2, 4, and 6 are even, they appear first in the list, followed by the odd numbers 17, 15, and 9.

2. Input: `1 -> 3 -> 5 -> 7`
Output: `1 -> 3 -> 5 -> 7`
Explanation: There is no even number, so no modification is needed.

**Constraints:** The input linked list can have at most `10^5` nodes, and the values of the nodes can range from `-10^5` to `10^5`. The linked list is represented as a singly linked list, where each node has a `data` attribute representing the node's value and a `next` attribute pointing to the next node in the list.

**Note:** The solution should be implemented in a way that modifies the original linked list in place, without creating a new linked list. The time complexity should be O(n), where n is the number of nodes in the linked list, and the space complexity should be O(1), as no additional space is required beyond the input linked list.
