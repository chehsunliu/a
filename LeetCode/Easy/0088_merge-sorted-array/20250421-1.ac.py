class Solution:
    def merge(self, nums1: List[int], m: int, nums2: List[int], n: int) -> None:
        tmp = [nums1[i] for i in range(m)]

        l, r = 0, 0
        for i in range(m + n):
            if l < m and r < n:
                if tmp[l] < nums2[r]:
                    nums1[i] = tmp[l]
                    l += 1
                else:
                    nums1[i] = nums2[r]
                    r += 1

            elif l < m:
                nums1[i] = tmp[l]
                l += 1

            elif r < n:
                nums1[i] = nums2[r]
                r += 1

            else:
                assert True


# 4 5 6 0 0 0
# 1 2 3