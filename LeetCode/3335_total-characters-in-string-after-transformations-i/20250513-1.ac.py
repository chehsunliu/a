class Solution:
    def lengthAfterTransformations(self, s: str, t: int) -> int:
        counts = [0 for _ in range(26)]
        for c in s:
            counts[ord(c) - ord("a")] += 1

        while t > 0:
            new_counts = [0 for _ in range(26)]

            if t >= 26:
                for i in range(25):
                    new_counts[i] += counts[i]
                    new_counts[i + 1] += counts[i]
                new_counts[25] += counts[25]
                new_counts[0] += counts[25]
                new_counts[1] += counts[25]
                t -= 26
            else:
                for i in range(25):
                    new_counts[i + 1] += counts[i]
                new_counts[0] += counts[25]
                new_counts[1] += counts[25]
                t -= 1

            counts = new_counts

        return sum(counts) % 1_000_000_007


# a b c y y
# ab bc cd yz yz
# abbcbccdcddeyzzabyzzab