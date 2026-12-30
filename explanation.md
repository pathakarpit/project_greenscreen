# Professor's Analysis: Segregate even and odd Elements in a Linked List

```
## Time Complexity Analysis
### Big O Notation
* The time complexity of the provided Python solution is O(N), where N is the number of nodes in the linked list.

### Explanation
* The loop runs N times because it iterates through each node in the linked list.
* Inside the loop, the dictionary lookup `if x in dict` (in this case, checking if a number is even or odd) takes O(1) time on average.
* Therefore, N * O(1) = O(N).

## Space Complexity Analysis
### Big O Notation
* The space complexity of the provided Python solution is O(N), where N is the number of nodes in the linked list.

### Explanation
* We use a dictionary/hash map to store at most N elements (in this case, the even and odd nodes).

## Step-by-Step Reconstruction Logic
### Variables and Initialization
* Initialize two dummy nodes: `even_head` and `odd_head`.
* Initialize two pointers: `even_tail` and `odd_tail`, pointing to the end of the even and odd lists, respectively.
* Initialize a pointer `current` to the head of the linked list.

### Loop Condition
* The loop runs as long as `current` points to a valid node in the linked list.

### Loop Body
* Inside the loop, check if the current node's data is even or odd using the modulo operator (`if current.data % 2 == 0`).
* If the current node's data is even:
	+ Set the `next` pointer of the current even tail node to the current node.
	+ Move the even tail pointer forward.
* If the current node's data is odd:
	+ Set the `next` pointer of the current odd tail node to the current node.
	+ Move the odd tail pointer forward.

### Math for Finding Complement
* The math used to find the complement is simply `target - current_num`. However, this is not used in this specific code. The complement is found by separating the even and odd nodes.

### If/Else Logic
* If the complement is found (i.e., we've separated the even and odd nodes):
	+ Set the `next` pointer of the last even tail node to the head of the odd list.
	+ Set the `next` pointer of the last odd tail node to `None`.
	+ Return the head of the even list (i.e., `even_head.next`).

* If the complement is not found (i.e., we've iterated through the entire linked list):
	+ Return `None`, indicating that no pair was found.

### Final Return Statement
* If no pair is found, return `None`.
```
