class Solution:
    def asteroidCollision(self, asteroids: list[int]) -> list[int]:
        stack = []
        for asteroid in asteroids:
            alive = 1
            if not stack:
                stack.append(asteroid)
                continue
            while stack and stack[-1] > 0 and asteroid < 0:
                if abs(stack[-1]) > abs(asteroid):
                    alive = 0
                    break
                elif abs(stack[-1]) < abs(asteroid):
                    stack.pop()
                    alive = 1
                else:
                    stack.pop()
                    alive = 0 
                    break
            if alive:
                stack.append(asteroid)
        return stack
