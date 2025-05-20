class Solution:
    def asteroidCollision(self, asteroids: List[int]) -> List[int]:
        stack = []
        for w in asteroids:
            if len(stack) == 0 or stack[-1] < 0 or w > 0:
                stack.append(w)
                continue

            while True:
                if len(stack) == 0 or stack[-1] < 0:
                    stack.append(w)
                    break

                if stack[-1] > -w:
                    break

                if stack[-1] == -w:
                    stack.pop()
                    break

                stack.pop()
        return stack