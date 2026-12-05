class Solution:
    def maxVowels(self, s: str, k: int) -> int:
        vowels = ["A","E","I","O","U","a","e","i","o","u"]
        curr_count=0
        l = 0
        max_count = 0
        window = s[:k]
        for char in window:
            if char in vowels:
                curr_count+=1
        max_count = max(max_count,curr_count)
        while (l + k)<len(s):
            if s[l+k] in vowels:
                curr_count += 1
            if s[l] in vowels:
                curr_count-=1
            l+=1
            max_count = max(curr_count,max_count)
        return max_count
        