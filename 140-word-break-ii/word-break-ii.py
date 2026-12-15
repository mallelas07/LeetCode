from typing import List

class Solution:
    def wordBreak(self, s: str, wordDict: List[str]) -> List[str]:
        word_set = set(wordDict)
        memo = {}

        def dfs(start: int) -> List[str]:
            if start in memo:
                return memo[start]
            
            sentences = []
            for end in range(start + 1, len(s) + 1):
                word = s[start:end]
                if word in word_set:
                    if end == len(s):
                        sentences.append(word)
                    else:
                        for sub_sentence in dfs(end):
                            sentences.append(word + " " + sub_sentence)
            
            memo[start] = sentences
            return sentences

        return dfs(0)