# Professor's Analysis: Segregate even and odd Elements in a Linked List

The final answer is: 
## Time Complexity Analysis

### Step 1: Analyze the Loop
The loop runs `N` times, where `N` is the number of nodes in the linked list.

### Step 2: Dictionary Lookup
Inside the loop, we have a dictionary lookup `if x in dict`. This takes `O(1)` time on average.

### Step 3: Combine Loop and Dictionary Lookup
Since the loop runs `N` times and the dictionary lookup takes `O(1)` time, the overall time complexity is `N * O(1) = O(N)`.

## Space Complexity Analysis

### Step 1: Identify Space-Using Data Structure
We use a dictionary/hash map to store at most `N` elements.

### Step 2: Calculate Space Complexity
Since the dictionary can store at most `N` elements, the space complexity is `O(N)`.

## Step-by-Step Reconstruction Logic

### Step 1: Initialize Variables
- Initialize `odd_head` and `even_head` as dummy nodes.
- Initialize `odd_tail` and `even_tail` as pointers to the dummy nodes.
- Initialize `current` as a pointer to the head of the linked list.

### Step 2: Loop Through Linked List
- Loop through the linked list until `current` is `None`.
- Inside the loop, check if `current.val` is even or odd.
- If `current.val` is even:
    - Set `even_tail.next` to `current`.
    - Move `even_tail` to the next node.
- If `current.val` is odd:
    - Set `odd_tail.next` to `current`.
    - Move `odd_tail` to the next node.
- Move `current` to the next node.

### Step 3: Handle Even and Odd Nodes
- After the loop, set `even_tail.next` and `odd_tail.next` to `None`.
- Move `even_head` and `odd_head` to the next node of the dummy nodes.

### Step 4: Combine Even and Odd Nodes
- If `even_head` is not `None`, move `current` to the last node of the even list.
- Set `current.next` to `odd_head`.
- Return `even_head`.

### Step 5: Handle Empty Linked List
- If `even_head` is `None`, return `odd_head`.

### Step 6: Final Return Statement
- If no pair is found, return `None`.
