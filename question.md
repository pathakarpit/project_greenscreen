# Segregate even and odd Elements in a Linked List

**Difficulty:** Medium  
**Link:** [https://www.geeksforgeeks.org/segregate-even-and-odd-elements-in-a-linked-list/](https://www.geeksforgeeks.org/segregate-even-and-odd-elements-in-a-linked-list/)

---

## Problem Statement

```markdown
# Problem Statement
Rearrange the nodes of a singly linked list such that all nodes containing even values appear before nodes containing odd values.

# Description
Given the head of a singly linked list, modify the list in place to have even values first, followed by odd values.

# Examples
### Example 1: Even values first
Input: 
8 -> 2 -> 4 -> 6 -> 17 -> 15 -> 9
Output: 
8 -> 2 -> 4 -> 6 -> 17 -> 15 -> 9
Explanation: Even values (8, 2, 4, 6) appear before odd values (17, 15, 9).

### Example 2: No even values
Input: 
1 -> 3 -> 5 -> 7
Output: 
1 -> 3 -> 5 -> 7
Explanation: No even values, so the original list remains unchanged.

### Example 3: Mixed even and odd values
Input: 
1 -> 3 -> 4 -> 6 -> 8 -> 9
Output: 
4 -> 6 -> 8 -> 1 -> 3 -> 9
Explanation: Even values (4, 6, 8) appear before odd values (1, 3, 9).

# Constraints
* Singly linked list
* Integers as node values
* Time complexity: O(n), where n is the number of nodes
* Space complexity: O(1), excluding the input list

# Solution
Implement the `divide` function to rearrange the linked list in place.
```
