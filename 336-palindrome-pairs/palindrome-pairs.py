class Solution:
    def palindromePairs(self, words: list[str]) -> list[list[int]]:
        def is_palindrome(s: str) -> bool:
            return s == s[::-1]
        
        word_map = {word: i for i, word in enumerate(words)}
        res = []
        
        for i, word in enumerate(words):
            n = len(word)
            for k in range(n + 1):
                prefix = word[:k]
                suffix = word[k:]
                
                # Case 1: prefix is palindrome -> [rev(suffix), word]
                if is_palindrome(prefix):
                    back = suffix[::-1]
                    if back in word_map and word_map[back] != i:
                        res.append([word_map[back], i])
                
                # Case 2: suffix is palindrome -> [word, rev(prefix)]
                # Skip k == n to avoid duplicates with k == 0
                if k != n and is_palindrome(suffix):
                    front = prefix[::-1]
                    if front in word_map and word_map[front] != i:
                        res.append([i, word_map[front]])
                        
        return res