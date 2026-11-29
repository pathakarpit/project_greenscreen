# Professor's Analysis: Segregate even and odd Elements in a Linked List

```
## Time Complexity Analysis
### Big O
O(N)

### Explanation
The loop runs `N` times, where `N` is the number of nodes in the linked list. The dictionary lookup `if x in dict` takes O(1) time on average. Therefore, N * O(1) = O(N).

## Space Complexity Analysis
### Big O
O(N)

### Explanation
We use a dictionary/hash map to store at most `N` elements.

## Step-by-Step Reconstruction Logic
### Initialize Variables
- `even_head`: a ListNode object with value 0
- `odd_head`: a ListNode object with value 0
- `even_tail`: `even_head` (initialized to the first even node)
- `odd_tail`: `odd_head` (initialized to the first odd node)
- `current`: the current node being processed (initialized to `head`)

### Loop Condition
The loop continues as long as `current` is not `None`.

### Loop Body
- If the current node's value is even (`current.val % 2 == 0`):
  - `even_tail.next = current`
  - `even_tail = even_tail.next`
- Else:
  - `odd_tail.next = current`
  - `odd_tail = odd_tail.next`
- `current = current.next` (move to the next node)

### After Loop
- `even_tail.next = odd_head.next` (connect the even tail to the odd head)
- `odd_tail.next = None` (set the odd tail to None)

### Final Return Statement
- If no pair is found, return `None`
```
