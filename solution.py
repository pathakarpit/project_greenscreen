# Problem: Segregate even and odd Elements in a Linked List
# Difficulty: Medium
# Link: https://www.geeksforgeeks.org/segregate-even-and-odd-elements-in-a-linked-list/

class Solution:
    def solve(self, nums):
        seen = {}
        for i, num in enumerate(nums):
            if num in seen:
                return seen[num]
            seen[num] = i
        return -1

########################################
# if __name__ == '__main__':
#     s = Solution()
#     # print(s.solve(inputs...))