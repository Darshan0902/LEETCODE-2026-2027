class Solution:
    def isPrefixString(self, s: str, words: list[str]) -> bool:
        curr = ""
        for c in words:
            curr += c
            if curr == s:
                return True
            if len(curr) > len(s):
                return False
        return False