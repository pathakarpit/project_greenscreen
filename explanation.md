# Professor's Analysis: Segregate even and odd Elements in a Linked List

```
## Time Complexity Analysis

* The loop runs `N` times, where `N` is the number of nodes in the linked list.
* The dictionary lookup `if x in dict` takes O(1) time on average.
* Therefore, `N * O(1) = O(N)`.

## Space Complexity Analysis

* The space complexity is O(N), where `N` is the number of nodes in the linked list.
* We use a dictionary/hash map to store at most `N` elements.

## Step-by-Step Reconstruction Logic

### Initialization

* `even_head` and `odd_head` are initialized as dummy nodes to simplify the code.
* `even` and `odd` are initialized as pointers to the beginning of the even and odd linked lists, respectively.
* `current` is initialized as a pointer to the head of the linked list.

### Loop Condition

* The loop condition is `while current:`, which means the loop will continue as long as `current` is not `None`.

### Loop Body

* Inside the loop body, we check if the current node's value is even or odd.
* If the current node's value is even, we set `even.next` to the current node and move `even` to the next node.
* If the current node's value is odd, we set `odd.next` to the current node and move `odd` to the next node.
* We move `current` to the next node.

### Handling Even and Odd Nodes

* After the loop, we set `even.next` to `odd_head.next` to connect the even linked list to the odd linked list.
* We set `odd.next` to `None` to prevent infinite loops.

### Final Return Statement

* Finally, we return `even_head.next`, which is the head of the merged linked list.
```
