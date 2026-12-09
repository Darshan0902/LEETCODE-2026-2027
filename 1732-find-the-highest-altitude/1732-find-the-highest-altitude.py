class Solution:
    def largestAltitude(self, gain: list[int]) -> int:
        max_alt = prefix_sum =0
        for i in range(0,len(gain)):
            prefix_sum += gain[i]
            max_alt  = max(max_alt,prefix_sum)
        return max_alt