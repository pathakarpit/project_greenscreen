# Problem: Segregate even and odd Elements in a Linked List
# Difficulty: Medium
# Link: https://www.geeksforgeeks.org/segregate-even-and-odd-elements-in-a-linked-list/

class Solution:
    def solve(self, N: int) -> list:
        if N == 0:
            return []
        elif N == 1:
            return [0]
        fib_sequence = [0, 1]
        for i in range(2, N):
            fib_sequence.append(fib_sequence[-1] + fib_sequence[-2])
        return fib_sequence[:N]

########################################
# if __name__ == '__main__':
#     s = Solution()
#     # print(s.solve(inputs...))