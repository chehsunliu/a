class Solution:
    def findCommonResponse(self, responses: List[List[str]]) -> str:
        rs = [set(r) for r in responses]

        counts = {}
        for r in rs:
            for s in r:
                counts[s] = counts.get(s, 0) + 1

        arr = []
        for s, count in counts.items():
            arr.append((-count, s))

        arr = sorted(arr)
        return arr[0][1]©leetcode