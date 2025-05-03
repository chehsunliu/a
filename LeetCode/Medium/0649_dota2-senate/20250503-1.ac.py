class Solution:
    def predictPartyVictory(self, senate: str) -> str:
        r_count = len([v for v in senate if v == "R"])
        d_count = len([v for v in senate if v == "D"])
        banned_r_count, banned_d_count = 0, 0
        q = deque(senate)

        while d_count > 0 and r_count > 0:
            if q[0] == "R" and banned_r_count > 0:
                q.popleft()
                banned_r_count -= 1
                r_count -= 1
                continue

            if q[0] == "D" and banned_d_count > 0:
                q.popleft()
                banned_d_count -= 1
                d_count -= 1
                continue

            if q[0] == "R":
                banned_d_count += 1
                q.append(q.popleft())

            else:
                banned_r_count += 1
                q.append(q.popleft())

        return "Radiant" if r_count > 0 else "Dire"