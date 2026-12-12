class Solution:
    def smallestEvenMultiple(self, n: int) -> int:
        multi = 2 * n
        greatestcd =gcd(2,n)          
        return multi // greatestcd