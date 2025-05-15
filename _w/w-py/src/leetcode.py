class Solution:
    def getLongestSubsequence(self, words: List[str], groups: List[int]) -> List[str]:
        ans = [0]

        for i in range(1, len(groups)):
            if groups[ans[-1]] == groups[i]:
                continue

            ans.append(i)

        return [words[i] for i in ans]
