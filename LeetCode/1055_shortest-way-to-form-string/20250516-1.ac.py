class Solution:
    def shortestWay(self, source: str, target: str) -> int:
        s_indices = {}
        for i in range(len(source)):
            if source[i] not in s_indices:
                s_indices[source[i]] = []
            s_indices[source[i]].append(i)

        count = 0
        prev_index = None
        for c in target:
            if c not in s_indices:
                return -1

            if prev_index is None:
                prev_index = s_indices[c][0]
                continue

            i = bisect.bisect_left(s_indices[c], prev_index + 1)
            if i < len(s_indices[c]):
                prev_index = s_indices[c][i]
            else:
                count += 1
                prev_index = s_indices[c][0]

        count += 1
        return count