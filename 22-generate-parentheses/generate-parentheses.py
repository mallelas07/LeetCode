class Solution:
    def generateParenthesis(self, n: int) -> list[str]:
        res = []
        
        def backtrack(open_count: int, close_count: int, path: list[str]):
            # Base case: used all n pairs
            if len(path) == 2 * n:
                res.append("".join(path))
                return
            
            # Choice 1: Add an opening parenthesis if we haven't reached n
            if open_count < n:
                path.append("(")
                backtrack(open_count + 1, close_count, path)
                path.pop()
                
            # Choice 2: Add a closing parenthesis if it matches an unclosed '('
            if close_count < open_count:
                path.append(")")
                backtrack(open_count, close_count + 1, path)
                path.pop()
                
        backtrack(0, 0, [])
        return res