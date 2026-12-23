# Problem: Segregate even and odd Elements in a Linked List
# Difficulty: Medium
# Link: https://www.geeksforgeeks.org/segregate-even-and-odd-elements-in-a-linked-list/

class Solution:
    def solve(self, raw_text):
        import re
        
        problem_statement_match = re.search(r'Problem Statement:(.*?)Constraints:', raw_text, re.DOTALL)
        if problem_statement_match:
            problem_statement = problem_statement_match.group(1).strip()
        else:
            problem_statement_match = re.search(r'Problem Statement:(.*)', raw_text, re.DOTALL)
            if problem_statement_match:
                problem_statement = problem_statement_match.group(1).strip()
            else:
                problem_statement = "No problem statement found"
        
        constraints_match = re.search(r'Constraints:(.*)', raw_text, re.DOTALL)
        if constraints_match:
            constraints = constraints_match.group(1).strip()
        else:
            constraints = "No constraints found"
        
        return {
            "Problem Statement": problem_statement,
            "Constraints": constraints
        }

########################################
# if __name__ == '__main__':
#     s = Solution()
#     # print(s.solve(inputs...))