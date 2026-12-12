class Solution:
    def addMinimum(self, word: str) -> int:
        block = 1
        for i in range(1,len(word)):
            if word[i] <= word[i-1]:
                block+=1
        return 3*block - len(word)