class Solution:
    def findMaxConsecutiveOnes(self, nums: List[int]) -> int:
        l = 0
        segments = []
        ans = 1

        for i in range(len(nums)):
            if i == l:
                if nums[i] == 0:
                    l += 1

            else:
                if nums[i] == 0:
                    segments.append([l, i])
                    l = i + 1

        if l != len(nums):
            segments.append([l, len(nums)])

        for seg in segments:
            seg_length = seg[1] - seg[0]
            ans = max(ans, seg_length)
            if seg_length < len(nums):
                ans = max(ans, seg_length + 1)

        for i in range(len(segments) - 1):
            seg1, seg2 = segments[i], segments[i + 1]
            if seg1[1] + 1 == seg2[0]:
                ans = max(ans, seg2[1] - seg1[0])

        return ans