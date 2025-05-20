class Solution:
    def asteroidCollision(self, asteroids: List[int]) -> List[int]:
        s = []
        for v in asteroids:
            if len(s) == 0 or s[-1] < 0 or v > 0:
                s.append(v)
                continue

            assert s[-1] > 0
            assert v < 0

            while True:
                if -v > s[-1]:
                    s.pop()
                    if len(s) == 0 or s[-1] < 0:
                        s.append(v)
                        break
                elif -v == s[-1]:
                    s.pop()
                    break
                else:
                    break

        return s

# 1 2 3 -2 3 -4 4