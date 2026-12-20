class Solution:
    def ladderLength(self, beginWord: str, endWord: str, wordList: list[str]) -> int:
        wordset = set(wordList)

        if endWord not in wordset:
            return 0
        
        q = deque([(beginWord, 1)])
        visited = {beginWord}

        while q:
            word, val = q.popleft()

            if word == endWord:
                return val
            
            for i in range(len(word)):
                for ch in "abcdefghijklmnopqrstuvwxyz":
                    newWord = word[:i] + ch + word[i+1:]

                    if newWord in wordset and newWord not in visited:
                        visited.add(newWord)
                        q.append((newWord, val + 1))

        return 0